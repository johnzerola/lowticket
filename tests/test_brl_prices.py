import unittest
from scripts.research_brl import parse_fragments

class BrazilPriceTests(unittest.TestCase):
    def test_cash_and_interest_total_are_distinct(self):
        price=parse_fragments('4 x de R$ 10,88 * Ou R$ 39,97 à vista Total de R$ 43,52')
        self.assertEqual(price['cash_price_brl'],39.97)
        self.assertEqual(price['default_payment_total_brl'],43.52)
        self.assertEqual((price['installment_count'],price['installment_brl']),(4,10.88))
    def test_installments_never_become_cash_price(self):
        price=parse_fragments('4 x de R$ 10,88 Total de R$ 43,52')
        self.assertIsNone(price['cash_price_brl'])
        self.assertEqual(price['default_payment_total_brl'],43.52)
    def test_single_price_is_not_claimed_as_explicit_cash(self):
        price=parse_fragments('R$ 55,90 Total de R$ 55,90')
        self.assertIsNone(price['cash_price_brl'])
        self.assertEqual(price['default_payment_total_brl'],55.9)
