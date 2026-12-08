"""Automated normal and boundary tests for the cleaning function."""
import unittest
import pandas as pd
from expense_analysis import clean_expenses

class TestExpenseCleaning(unittest.TestCase):
    def test_normal_row_is_retained_and_trimmed(self):
        data = pd.DataFrame([{
            "date": "2026-02-01", "category": " Food ",
            "amount": "125.50", "description": " Lunch "
        }])
        result = clean_expenses(data)
        self.assertEqual(len(result), 1)
        self.assertEqual(result.loc[0, "category"], "Food")
        self.assertEqual(result.loc[0, "description"], "Lunch")
        self.assertAlmostEqual(result.loc[0, "amount"], 125.50)

    def test_duplicate_is_removed(self):
        row = {"date": "2026-02-01", "category": "Food",
               "amount": 100, "description": "Lunch"}
        result = clean_expenses(pd.DataFrame([row, row]))
        self.assertEqual(len(result), 1)

    def test_missing_required_values_are_removed(self):
        data = pd.DataFrame([
            {"date": "2026-02-01", "category": None, "amount": 100, "description": "x"},
            {"date": "2026-02-01", "category": "Food", "amount": None, "description": "x"},
        ])
        self.assertEqual(len(clean_expenses(data)), 0)

    def test_invalid_date_and_non_positive_amount_are_removed(self):
        data = pd.DataFrame([
            {"date": "bad-date", "category": "Food", "amount": 100, "description": "x"},
            {"date": "2026-02-01", "category": "Food", "amount": 0, "description": "zero"},
            {"date": "2026-02-01", "category": "Food", "amount": -1, "description": "negative"},
        ])
        self.assertEqual(len(clean_expenses(data)), 0)

    def test_empty_dataframe_returns_empty_dataframe(self):
        data = pd.DataFrame(columns=["date", "category", "amount", "description"])
        self.assertEqual(len(clean_expenses(data)), 0)

    def test_missing_column_raises_error(self):
        data = pd.DataFrame([{"date": "2026-02-01", "category": "Food", "amount": 10}])
        with self.assertRaises(ValueError):
            clean_expenses(data)

if __name__ == "__main__":
    unittest.main(verbosity=2)
