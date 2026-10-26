import argparse
import json
import os
import sqlite3
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

STATIC = Path(__file__).parent / 'static'
KINDS = {'observado', 'inferência', 'hipótese', 'indisponível'}
WEIGHTS = {'demanda': 30, 'diferenciacao': 25, 'producao': 20, 'distribuicao': 15, 'seguranca': 10}

def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript('''
    CREATE TABLE IF NOT EXISTS opportunity (
      id INTEGER PRIMARY KEY, title TEXT NOT NULL, problem TEXT NOT NULL,
      country TEXT NOT NULL, language TEXT NOT NULL, created_at TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS evidence (
      id INTEGER PRIMARY KEY, opportunity_id INTEGER NOT NULL REFERENCES opportunity(id),
      kind TEXT NOT NULL, url TEXT NOT NULL, note TEXT NOT NULL, created_at TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS assessment (
      opportunity_id INTEGER PRIMARY KEY REFERENCES opportunity(id),
      scores TEXT NOT NULL, rationale TEXT NOT NULL, updated_at TEXT NOT NULL);
    ''')
    return db

def required(data, key, limit=4000):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f'Campo inválido: {key}')
    return value.strip()

def now():
    return datetime.now(timezone.utc).isoformat()

def create(db, resource, data):
    if resource == 'opportunities':
        values = [required(data, k) for k in ('title', 'problem', 'country', 'language')]
        cur = db.execute('INSERT INTO opportunity(title,problem,country,language,created_at) VALUES(?,?,?,?,?)', (*values, now()))
    elif resource == 'evidence':
        kind, url, note = (required(data, k) for k in ('kind', 'url', 'note'))
        if kind not in KINDS:
            raise ValueError('Classificação inválida')
        parsed = urlsplit(url)
        if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username or parsed.password:
            raise ValueError('Use uma URL HTTP(S) pública sem credenciais')
        cur = db.execute('INSERT INTO evidence(opportunity_id,kind,url,note,created_at) VALUES(?,?,?,?,?)', (data.get('opportunity_id'), kind, url, note, now()))
    elif resource == 'assessments':
        scores = data.get('scores', {})
        if set(scores) != set(WEIGHTS) or any(type(v) is not int or not 0 <= v <= 5 for v in scores.values()):
            raise ValueError('Informe as cinco notas inteiras de 0 a 5')
        rationale = required(data, 'rationale')
        cur = db.execute('INSERT INTO assessment VALUES(?,?,?,?) ON CONFLICT(opportunity_id) DO UPDATE SET scores=excluded.scores,rationale=excluded.rationale,updated_at=excluded.updated_at', (data.get('opportunity_id'), json.dumps(scores), rationale, now()))
    else:
        raise ValueError('Recurso inválido')
    db.commit()
    return {'id': cur.lastrowid}

def snapshot(db):
    opportunities = [dict(r) for r in db.execute('SELECT * FROM opportunity ORDER BY id DESC')]
    evidence = [dict(r) for r in db.execute('SELECT * FROM evidence ORDER BY id DESC')]
    assessments = {r['opportunity_id']: dict(r) for r in db.execute('SELECT * FROM assessment')}
    for item in opportunities:
        sources = {e['url'] for e in evidence if e['opportunity_id'] == item['id'] and e['kind'] == 'observado'}
        assessment = assessments.get(item['id'])
        item['score'] = None
        item['rationale'] = ''
        if assessment:
            scores = json.loads(assessment['scores'])
            item['score'] = round(sum(scores[k] * w / 5 for k, w in WEIGHTS.items()), 1)
            item['rationale'] = assessment['rationale']
        item['observed_sources'] = len(sources)
        item['confidence'] = 'sem evidências' if not sources else 'preliminar — revisão necessária'
    opportunities.sort(key=lambda o: (o['score'] is not None, o['score'] or 0), reverse=True)
    return {'opportunities': opportunities, 'evidence': evidence, 'weights': WEIGHTS}

class Handler(BaseHTTPRequestHandler):
    def respond(self, status, body, content_type='application/json; charset=utf-8'):
        raw = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(raw)))
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Security-Policy', "default-src 'self'; style-src 'self'; script-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == '/api/state':
            with connect(self.server.db_path) as db:
                return self.respond(200, snapshot(db))
        if path == '/api/health':
            with connect(self.server.db_path) as db:
                db.execute('SELECT count(*) FROM opportunity').fetchone()
            return self.respond(200, {'status': 'ok'})
        files = {'/': ('index.html', 'text/html'), '/app.js': ('app.js', 'text/javascript'), '/style.css': ('style.css', 'text/css')}
        if path not in files:
            return self.respond(404, {'error': 'Não encontrado'})
        name, mime = files[path]
        self.respond(200, (STATIC / name).read_bytes(), mime + '; charset=utf-8')

    def do_POST(self):
        # Local-only tool: reject browser cross-origin writes, including DNS-rebinding hosts.
        host = self.headers.get('Host', '')
        if host not in {f'127.0.0.1:{self.server.server_port}', f'localhost:{self.server.server_port}'}:
            return self.respond(403, {'error': 'Host não permitido'})
        origin = self.headers.get('Origin')
        if origin and origin != f'http://{host}':
            return self.respond(403, {'error': 'Origem não permitida'})
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if not 0 < length <= 32768:
                raise ValueError('Tamanho inválido')
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError('Objeto JSON obrigatório')
            resource = {'/api/opportunities': 'opportunities', '/api/evidence': 'evidence', '/api/assessments': 'assessments'}.get(self.path)
            with connect(self.server.db_path) as db:
                result = create(db, resource, data)
            self.respond(201, result)
        except (ValueError, TypeError, sqlite3.IntegrityError):
            self.respond(400, {'error': 'Dados inválidos. Confira campos, notas, URL e oportunidade.'})

def serve(db_path, port=8000):
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    connect(db_path).close()
    server = ThreadingHTTPServer(('127.0.0.1', port), Handler)
    server.db_path = str(db_path)
    return server

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=8000)
    parser.add_argument('--db', default=os.environ.get('BRANDOS_DB', '.data/brandos.sqlite3'))
    args = parser.parse_args()
    server = serve(args.db, args.port)
    print(f'BrandOS local iniciado na porta {server.server_port}', flush=True)
    server.serve_forever()

if __name__ == '__main__':
    main()
