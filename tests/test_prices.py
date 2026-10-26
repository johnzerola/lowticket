import json
import unittest
from scripts.research_prices import parse_price

class PublicPriceTests(unittest.TestCase):
    def page(self, display, nodes):
        return '<div data-testid="product-price">'+display+'</div><script id="__NUXT_DATA__" type="application/json">'+json.dumps(nodes)+'</script>'
    def test_preserves_usd_without_converting_to_brl(self):
        result=parse_price(self.page('$9.00',[{'value':1,'currency':2},9,'USD']))
        self.assertEqual((result['amount'],result['currency']),(9,'USD'))
    def test_brazilian_number_format(self):
        result=parse_price(self.page('R$&nbsp;1.234,56',[{'value':1,'currency':2},1234.56,'BRL']))
        self.assertEqual((result['amount'],result['currency']),(1234.56,'BRL'))
    def test_ambiguous_multiple_amounts_not_reported_as_confirmed_price(self):
        result=parse_price(self.page('$9.00',[{'value':1,'currency':2},9,'USD',{'value':4,'currency':2},20]))
        self.assertIsNone(result['currency'])
    def test_absent_or_mismatched_price_not_invented(self):
        self.assertIsNone(parse_price('<div>Preço indisponível</div>')['amount'])
        self.assertIsNone(parse_price(self.page('$9.00',[{'value':1,'currency':2},99,'USD']))['amount'])

if __name__ == '__main__':unittest.main()
