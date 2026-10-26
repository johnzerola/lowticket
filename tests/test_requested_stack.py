"""Contracts for the local stack: provenance, privacy, host isolation and paid gates."""
import contextlib
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest.mock import patch

from factory import stack
from scripts import download_factory_sources as sources

ROOT=Path(__file__).resolve().parents[1]

class RequestedStackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=stack.ThreadingHTTPServer(('127.0.0.1',0),stack.Handler)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
        cls.base='http://127.0.0.1:'+str(cls.server.server_port)

    @classmethod
    def tearDownClass(cls):cls.server.shutdown();cls.server.server_close();cls.thread.join()

    def test_all_requested_sources_are_present_and_pinned(self):
        rows=json.loads((ROOT/'tooling/requested-stack-sources.lock.json').read_text())['sources']
        self.assertEqual(len(rows),21)
        for row in rows:
            self.assertEqual(row['status'],'downloaded');self.assertRegex(row['commit'],r'^[a-f0-9]{40}$')
            self.assertTrue((ROOT/row['source_path']/'.brandos-source.json').is_file())
        self.assertEqual(next(r for r in rows if r['repository']=='lppucci/brandy')['use_policy'],'reference_only_pending_license')

    def test_product_api_keeps_clinical_and_checkout_gates(self):
        with urllib.request.urlopen(self.base+'/api/products') as r:products=json.load(r)
        self.assertEqual(len(products),7);self.assertTrue(all(not p['checkout_enabled'] for p in products))
        self.assertEqual({p['slug'] for p in products if p['clinical_review_required']},{'primeiros-dias','cada-crianca'})

    def test_hub_does_not_expose_local_secrets(self):
        with urllib.request.urlopen(self.base+'/api/status') as r:body=r.read().decode()
        secrets=[line.split('=',1)[1] for line in (ROOT/'.data/stack/runtime.env').read_text().splitlines() if '=' in line]
        access=ROOT/'.data/stack/local-access.json'
        if access.exists():secrets.append(json.loads(access.read_text())['n8n']['password'])
        self.assertTrue(all(value not in body for value in secrets if value),'A local secret was exposed.')

    def test_untrusted_host_and_arbitrary_files_are_rejected(self):
        request=urllib.request.Request(self.base+'/api/health',headers={'Host':'untrusted.example'})
        with self.assertRaises(urllib.error.HTTPError) as ctx:urllib.request.urlopen(request)
        self.assertEqual(ctx.exception.code,403)
        for path in ['/../../.data/stack/runtime.env','/api/products/not-a-product']:
            with self.assertRaises(urllib.error.HTTPError) as ctx:urllib.request.urlopen(self.base+path)
            self.assertEqual(ctx.exception.code,404)

    def test_profiles_only_publish_loopback_and_images_are_pinned(self):
        config=json.loads((ROOT/'config/stack/compose.json').read_text())
        for service in config['services'].values():
            self.assertIn('@sha256:',service['image']);self.assertEqual(service['restart'],'no')
            self.assertTrue(all(port.startswith('127.0.0.1:') for port in service.get('ports',[])))

    def test_manual_workflow_has_no_publisher_or_schedule(self):
        workflow=json.loads((ROOT/'config/stack/workflows/product-context.json').read_text())
        self.assertFalse(workflow['active'])
        self.assertEqual({n['type'] for n in workflow['nodes']},{'n8n-nodes-base.manualTrigger','n8n-nodes-base.httpRequest'})
        self.assertEqual(next(n['parameters']['url'] for n in workflow['nodes'] if 'url' in n['parameters']),'http://127.0.0.1:8300/api/products/rotina21')

    def test_abook_does_not_use_inherited_provider_key(self):
        env=os.environ.copy();env['OPENAI_API_KEY']='inherited-test-value';env.pop('BRANDOS_ENABLE_PAID_MODELS',None)
        result=subprocess.run([sys.executable,str(ROOT/'scripts/abook.py'),'outline','test'],env=env,capture_output=True,text=True,timeout=8)
        self.assertNotEqual(result.returncode,0);self.assertIn('Nenhuma chamada foi feita',result.stderr)
        self.assertNotIn('inherited-test-value',result.stdout+result.stderr)

    def test_absolute_archive_link_is_preserved_as_inert_metadata(self):
        archive=io.BytesIO()
        with tarfile.open(fileobj=archive,mode='w:gz') as tar:
            content=b'original source';member=tarfile.TarInfo('snapshot/readme.txt');member.size=len(content);tar.addfile(member,io.BytesIO(content))
            link=tarfile.TarInfo('snapshot/share');link.type=tarfile.SYMTYPE;link.linkname='/outside/source';tar.addfile(link)
        payload=archive.getvalue()
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(sources,'ROOT',Path(tmp)),patch.object(sources.urllib.request,'urlopen',return_value=io.BytesIO(payload)),contextlib.redirect_stdout(io.StringIO()):
                record=sources.download({'repository':'Example/safe','commit':'a'*40})
            self.assertEqual(record['status'],'downloaded');folder=Path(record['source_path'])
            self.assertEqual((folder/'readme.txt').read_bytes(),b'original source');self.assertFalse((folder/'share').exists());self.assertEqual(len(record['inert_links']),1)

if __name__=='__main__':unittest.main()
