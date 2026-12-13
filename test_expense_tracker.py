import os
import tempfile
import unittest

import expense_tracker as et

SAMPLE = [
    {"id": 1, "date": "2026-12-01", "category": "Food", "description": "Lunch at canteen", "amount": 120.0},
    {"id": 2, "date": "2026-12-03", "category": "Travel", "description": "Train pass", "amount": 450.5},
    {"id": 3, "date": "2026-11-28", "category": "Food", "description": "Pizza with friends", "amount": 300.0},
]


class TestValidation(unittest.TestCase):
    def test_parse_date(self):
        self.assertEqual(et.parse_date("2026-12-13"), "2026-12-13")
        self.assertIsNone(et.parse_date("13-12-2026"))
        self.assertIsNone(et.parse_date("2026-02-30"))

    def test_parse_amount(self):
        self.assertEqual(et.parse_amount("99.999"), 100.0)
        self.assertIsNone(et.parse_amount("-5"))
        self.assertIsNone(et.parse_amount("0"))
        self.assertIsNone(et.parse_amount("abc"))
        self.assertIsNone(et.parse_amount("nan"))

    def test_next_id(self):
        self.assertEqual(et.next_id([]), 1)
        self.assertEqual(et.next_id(SAMPLE), 4)


class TestOperations(unittest.TestCase):
    def test_filter_by_category(self):
        self.assertEqual(len(et.filter_by_category(SAMPLE, "food")), 2)

    def test_filter_by_month(self):
        self.assertEqual(len(et.filter_by_month(SAMPLE, "2026-12")), 2)

    def test_search(self):
        self.assertEqual(et.search_expenses(SAMPLE, "PIZZA")[0]["id"], 3)

    def test_totals(self):
        self.assertEqual(et.total_amount(SAMPLE), 870.5)
        totals = et.totals_by_category(SAMPLE)
        self.assertEqual(list(totals)[0], "Travel" if totals["Travel"] > totals["Food"] else "Food")
        self.assertEqual(totals["Food"], 420.0)


class TestFileHandling(unittest.TestCase):
    def test_save_and_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "test.csv")
            et.save_expenses(SAMPLE, path)
            self.assertEqual(et.load_expenses(path), SAMPLE)

    def test_load_missing_file(self):
        self.assertEqual(et.load_expenses("does_not_exist.csv"), [])


if __name__ == "__main__":
    unittest.main()
