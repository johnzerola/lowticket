import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from brandos.app import connect, create, snapshot, serve

class LabTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / 'test.sqlite3'
        self.db = connect(self.path)
    def tearDown(self):
        self.db.close()
        self.tmp.cleanup()
    def opportunity(self):
        return create(self.db, 'opportunities', dict(title='Filhotes', problem='Rotina inicial', country='Brasil', language='pt-BR'))['id']
    def test_empty_is_not_fake_research(self):
        self.assertEqual(snapshot(self.db)['opportunities'], [])
    def test_persistence_and_no_score_without_assessment(self):
        self.opportunity()
        with connect(self.path) as other:
            item = snapshot(other)['opportunities'][0]
        self.assertIsNone(item['score'])
        self.assertEqual(item['confidence'], 'sem evidências')
    def test_score_separate_from_confidence_and_upsert(self):
        oid = self.opportunity()
        data = dict(opportunity_id=oid, scores=dict(demanda=5,diferenciacao=0,producao=0,distribuicao=0,seguranca=0), rationale='Hipótese sem validação')
        create(self.db, 'assessments', data)
        self.assertEqual(snapshot(self.db)['opportunities'][0]['score'], 30)
        self.assertEqual(snapshot(self.db)['opportunities'][0]['confidence'], 'sem evidências')
        data['scores']['seguranca'] = 5
        create(self.db, 'assessments', data)
        self.assertEqual(snapshot(self.db)['opportunities'][0]['score'], 40)
    def test_invalid_scores_rejected(self):
        oid = self.opportunity()
        with self.assertRaises(ValueError):
            create(self.db, 'assessments', dict(opportunity_id=oid, scores={'demanda': 9}, rationale='Teste'))
    def test_url_validation_and_foreign_key(self):
        oid = self.opportunity()
        for url in ['javascript:alert(1)', 'https://user:secret@example.com']:
            with self.assertRaises(ValueError):
                create(self.db, 'evidence', dict(opportunity_id=oid,kind='observado',url=url,note='Teste'))
        import sqlite3
        with self.assertRaises(sqlite3.IntegrityError):
            create(self.db, 'evidence', dict(opportunity_id=999,kind='observado',url='https://example.com',note='Teste'))
    def test_only_observed_sources_count(self):
        oid = self.opportunity()
        for kind in ['hipótese','observado','observado']:
            create(self.db, 'evidence', dict(opportunity_id=oid,kind=kind,url='https://example.com',note='Registro manual'))
        self.assertEqual(snapshot(self.db)['opportunities'][0]['observed_sources'], 1)
    def test_http_flow_and_cross_origin_protection(self):
        server = serve(self.path, 0)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f'http://127.0.0.1:{server.server_port}'
        try:
            with urlopen(base + '/') as r:
                self.assertIn(b'BrandOS', r.read())
            payload = json.dumps(dict(title='Rotina',problem='Organização',country='Brasil',language='pt-BR')).encode()
            with urlopen(Request(base+'/api/opportunities', data=payload, headers={'Content-Type':'application/json'})) as r:
                self.assertEqual(r.status, 201)
            with urlopen(base+'/api/state') as r:
                self.assertEqual(len(json.load(r)['opportunities']), 1)
            with self.assertRaises(HTTPError) as error:
                urlopen(Request(base+'/api/opportunities', data=payload, headers={'Origin':'https://evil.example'}))
            self.assertEqual(error.exception.code, 403)
            with self.assertRaises(HTTPError) as error:
                urlopen(Request(base+'/api/opportunities', data=b'[]'))
            self.assertEqual(error.exception.code, 400)
        finally:
            server.shutdown(); server.server_close(); thread.join()

if __name__ == '__main__': unittest.main()
