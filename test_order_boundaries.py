"""Extra boundary checks for ShareBite and regression coverage for issue #4."""
import unittest
from decimal import Decimal

from rules import can_create, order_status


class OrderBoundaryTests(unittest.TestCase):
    def test_one_person_is_rejected(self):
        self.assertFalse(can_create(1, 100))

    def test_two_people_can_order_at_minimum(self):
        self.assertTrue(can_create(2, 100))

    def test_one_halala_short(self):
        self.assertEqual(order_status(Decimal("99.99")), "on_hold")

    def test_float_meals_total_exactly_100(self):
        self.assertEqual(order_status(30.00 + 38.01 + 31.99), "ready")

    def test_exact_decimal_is_not_rounded_up(self):
        self.assertEqual(order_status(Decimal("99.99999999999999")), "on_hold")


if __name__ == "__main__":
    unittest.main()
