import unittest
from factory.campaigns import unit_economics, readiness


class CampaignPlanningTest(unittest.TestCase):
    def test_refunds_costs_and_profit_reduce_affordable_cpa(self):
        result = unit_economics("37", "7", "3", "8")
        self.assertEqual(result["break_even_cpa"], "27")
        self.assertEqual(result["target_cpa"], "19")
        self.assertNotEqual(result["break_even_gross_roas"], "1")

    def test_no_feasible_acquisition_budget_is_not_positive(self):
        self.assertIsNone(unit_economics(10, 8, 3, 0)["break_even_cpa"])
        self.assertIsNone(unit_economics(10, 2, 0, 9)["target_cpa"])

    def test_invalid_values_are_rejected(self):
        for value in (None, True, "NaN", "Infinity", "-1", "not money"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                unit_economics(value, 0, 0, 0)

    def test_zero_or_negative_budget_and_truthy_strings_do_not_enable_readiness(self):
        result = readiness({"account_authorized": "yes", "total_budget": -10, "daily_budget": 0})
        self.assertIn("account_authorized", result["missing"])
        self.assertIn("total_budget", result["missing"])
        self.assertIn("daily_budget", result["missing"])
        self.assertFalse(result["execution_supported"])

    def test_complete_plan_still_cannot_execute(self):
        config = {key: True for key in ("account_authorized", "product_deliverable", "checkout_verified", "tracking_verified")}
        config.update(currency="BRL", total_budget=100, daily_budget=10, target_cpa=12,
                      start_at="2026-11-01", end_at="2026-11-10", attribution_window="explicit", stop_rule="explicit")
        self.assertTrue(readiness(config)["planning_inputs_complete"])
        self.assertFalse(readiness(config)["execution_supported"])
        config["daily_budget"] = 200
        self.assertIn("daily_budget_exceeds_total", readiness(config)["missing"])


if __name__ == "__main__":
    unittest.main()
