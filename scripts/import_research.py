"""Importa uma rodada revisada sem duplicar nem alterar registros já importados.
Execute: python -m scripts.import_research --folder market_research/2026-10-21
"""
import argparse
import json
from pathlib import Path
from brandos.app import connect, now


def import_round(db_path, folder):
    folder = Path(folder)
    recommendations = json.loads((folder / 'recommendations.json').read_text(encoding='utf-8'))
    observations = {r['hypothesis']: r for r in json.loads((folder / 'hotmart_observations.json').read_text(encoding='utf-8'))}
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    db = connect(db_path)
    added = {'opportunities': 0, 'evidence': 0}
    try:
        db.execute('CREATE TABLE IF NOT EXISTS research_import (key TEXT PRIMARY KEY, row_id INTEGER NOT NULL)')
        with db:
            for rec in recommendations:
                key = f'{folder.name}:{rec["key"]}'
                old = db.execute('SELECT row_id FROM research_import WHERE key=?', (key,)).fetchone()
                if old:
                    oid = old['row_id']
                else:
                    cur = db.execute('INSERT INTO opportunity(title,problem,country,language,created_at) VALUES(?,?,?,?,?)', (rec['title'], rec['problem']+' Produto proposto (hipótese): '+rec['product'], 'Brasil', 'pt-BR', now()))
                    oid = cur.lastrowid
                    db.execute('INSERT INTO research_import VALUES(?,?)', (key, oid))
                    db.execute('INSERT INTO assessment VALUES(?,?,?,?)', (oid, json.dumps(rec['scores']), rec['rationale'], now()))
                    added['opportunities'] += 1
                for offer in observations[rec['key']]['offers']:
                    ekey = key + ':' + offer['url']
                    if db.execute('SELECT 1 FROM research_import WHERE key=?', (ekey,)).fetchone():
                        continue
                    review = offer.get('review_summary')
                    note = f'Oferta pública observada: {offer["title"]}. Coleta: {offer.get("checked_at", observations[rec["key"]]["checked_at"])}. País declarado: {offer.get("country", "indisponível")}. Preço: indisponível. '
                    if review:
                        note += f'A página informa nota {review.get("rating")} com {review.get("totalReviews")} avaliações; atualização informada {review.get("lastUpdate")}. '
                    else:
                        note += 'Sem avaliações observadas nesta coleta. '
                    note += 'Procedência: coleta de HTML público pelo script research_hotmart.py, com revisão documental. Não comprova vendas, lucro, anúncios ativos ou demanda atual.'
                    cur = db.execute('INSERT INTO evidence(opportunity_id,kind,url,note,created_at) VALUES(?,?,?,?,?)', (oid, 'observado', offer['url'], note, now()))
                    db.execute('INSERT INTO research_import VALUES(?,?)', (ekey, cur.lastrowid))
                    added['evidence'] += 1
    finally:
        db.close()
    return added

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--folder', required=True)
    parser.add_argument('--db', default='.data/brandos.sqlite3')
    args = parser.parse_args()
    print(json.dumps(import_round(args.db, args.folder)))
