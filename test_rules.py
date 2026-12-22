import unittest
from rules import can_create, order_status

LIMIT_CASES = [
    (6, 100, True),  # TC1
    (7, 100, False),  # TC2
]
SPECIAL_CASES = [
    (99, "on_hold"),  # TC3
    (100, "ready"),  # TC4
]


class RuleTests(unittest.TestCase):
    def test_limit(self):
        for people, total, expected in LIMIT_CASES:
            with self.subTest(people=people):
                self.assertEqual(can_create(people, total), expected)

    def test_special(self):
        for total, expected in SPECIAL_CASES:
            with self.subTest(total=total):
                self.assertEqual(order_status(total), expected)


if __name__ == "__main__":
    unittest.main()
