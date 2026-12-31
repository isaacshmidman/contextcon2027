import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from planner.calculator import fund_after, income_lost, left_to_assign, months_to_pay_off
from planner.plans import check_plan, compare, known_receipts, load


class PlannerTest(unittest.TestCase):
    def setUp(self):
        self.household = load("household.json")
        self.plans = load("plans.json")

    def test_money_left_each_month(self):
        self.assertEqual(left_to_assign(self.household), 2600)

    def test_card_is_paid_off_in_may(self):
        card = self.household["debts"]["credit_card"]
        payment = card["minimum_payment"] + self.plans["january"]["extra_credit_card"]["amount"]
        self.assertEqual(months_to_pay_off(card["balance"], card["annual_rate"], payment), 5)

    def test_payment_below_interest_is_rejected(self):
        with self.assertRaises(ValueError):
            months_to_pay_off(6000, 0.22, 110)

    def test_paid_debt_needs_no_months(self):
        self.assertEqual(months_to_pay_off(0, 0.22, 100), 0)

    def test_leave_and_emergency_fund(self):
        self.assertEqual(income_lost(self.household["monthly_income"]["Jordan"], 2), 6800)
        start = self.household["savings"]["emergency_fund"]
        january, march = (self.plans[p]["emergency_fund"]["amount"] for p in ("january", "march"))
        self.assertEqual(fund_after(start, [january] * 5), 9500)
        self.assertEqual(fund_after(start, [january] * 2 + [march] * 3), 11900)

    def test_both_plans_are_valid(self):
        for plan in self.plans.values():
            check_plan(plan, self.household, known_receipts())

    def test_bad_plans_are_rejected(self):
        for change in ({"amount": 1}, {"receipts": []}, {"receipts": ["MEM-999"]}):
            plan = copy.deepcopy(self.plans["march"])
            plan["house_fund"].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                check_plan(plan, self.household, known_receipts())

    def test_baby_changes_two_lines(self):
        rows = compare(self.plans["january"], self.plans["march"])
        self.assertEqual([r["line"] for r in rows if r["changed"]], ["emergency_fund", "house_fund"])


if __name__ == "__main__":
    unittest.main()
