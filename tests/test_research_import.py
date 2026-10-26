import json
import tempfile
import unittest
from pathlib import Path
from brandos.app import connect, snapshot
from scripts.import_research import import_round
from scripts.import_prices import import_prices

class ResearchImportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name) / 'round'
        self.folder.mkdir()
        self.db_path = Path(self.temp.name) / 'test.sqlite3'
        self.rec = {'key':'pets','title':'Filhotes','problem':'Organização','product':'Kit','scores':{'demanda':1,'diferenciacao':2,'producao':3,'distribuicao':1,'seguranca':3},'rationale':'Avaliação preliminar'}
        self.obs = [{'hypothesis':'pets','checked_at':'2026-10-21T17:00:00+00:00','offers':[{'title':'Oferta','url':'https://example.com/produto','country':'Brasil'}]}]
    def tearDown(self):
        self.temp.cleanup()
    def write(self, recommendations):
        (self.folder/'recommendations.json').write_text(json.dumps(recommendations))
        (self.folder/'hotmart_observations.json').write_text(json.dumps(self.obs))
    def test_repeat_import_preserves_user_changes_and_unknown_price(self):
        self.write([self.rec])
        self.assertEqual(import_round(self.db_path,self.folder),{'opportunities':1,'evidence':1})
        with connect(self.db_path) as db:
            db.execute("UPDATE opportunity SET title='Edição do usuário'")
            db.commit()
        self.assertEqual(import_round(self.db_path,self.folder),{'opportunities':0,'evidence':0})
        with connect(self.db_path) as db:
            data=snapshot(db)
        self.assertEqual(data['opportunities'][0]['title'],'Edição do usuário')
        self.assertIn('Preço: indisponível',data['evidence'][0]['note'])
    def test_prices_append_without_rewriting_history_and_are_idempotent(self):
        self.write([self.rec])
        import_round(self.db_path,self.folder)
        price={'offer_url':'https://example.com/produto','checkout_url':'https://pay.hotmart.com/TEST','title':'Oferta','amount':9,'currency':'USD','displayed_price':'$9.00','checked_at':'2026-10-21T18:00:00+00:00'}
        file=self.folder/'prices.json'
        file.write_text(json.dumps([price,dict(price,amount=None)]))
        self.assertEqual(import_prices(self.db_path,file),{'added':1,'skipped':1})
        self.assertEqual(import_prices(self.db_path,file),{'added':0,'skipped':2})
        with connect(self.db_path) as db:
            data=snapshot(db)
        self.assertEqual(len(data['evidence']),2)
        self.assertIn('Preço: indisponível',data['evidence'][1]['note'])
        self.assertIn('USD',data['evidence'][0]['note'])
        self.assertIn('Não houve conversão para BRL',data['evidence'][0]['note'])
    def test_brazil_cash_price_not_replaced_by_installment_total(self):
        self.write([self.rec])
        import_round(self.db_path,self.folder)
        record={'offer_url':'https://example.com/produto','checkout_url':'https://pay.hotmart.com/TEST','title':'Oferta','selected_country':'BR','cash_price_brl':39.97,'displayed_price':'4 x de R$ 10,88','default_payment_total_brl':43.52,'checked_at':'2026-10-21T18:00:00+00:00'}
        filename=self.folder/'brl.json';filename.write_text(json.dumps([record]))
        self.assertEqual(import_prices(self.db_path,filename)['added'],1)
        with connect(self.db_path) as db:note=snapshot(db)['evidence'][0]['note']
        self.assertIn('Preço à vista explicitamente declarado: BRL 39.97',note)
        self.assertIn('Total do pagamento padrão exibido: BRL 43.52',note)
        self.assertIn('Brasil selecionado',note)
    def test_failure_rolls_back_entire_round(self):
        self.write([self.rec,{'key':'missing'}])
        with self.assertRaises(KeyError):
            import_round(self.db_path,self.folder)
        with connect(self.db_path) as db:
            self.assertEqual(snapshot(db)['opportunities'],[])
            self.assertEqual(db.execute('SELECT count(*) FROM research_import').fetchone()[0],0)

if __name__ == '__main__': unittest.main()
