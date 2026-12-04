"""Tests for the functions in credit.py. Run with: pytest"""

import pandas as pd

from credit import check_data, compare_with_saved, split_change

MONTHS = pd.date_range("2026-01-31", periods=4, freq="ME")


def test_parts_add_up_to_the_change():
    data = pd.DataFrame({"overdue_loans": [100, 90, 95, 80], "total_loans": [1000, 1010, 990, 1000]}, index=MONTHS)
    result = split_change(data).dropna()
    total_of_parts = result["overdue_part"] + result["total_part"]
    assert (total_of_parts - result["change"]).abs().max() < 1e-12


def test_missing_month_is_found():
    data = pd.DataFrame({"value": [1.0, 2.0, 3.0]}, index=MONTHS.delete(1))
    assert check_data(data)["missing_months"] == 1


def test_revision_and_new_month_are_found():
    saved = pd.Series([4.25, 4.30, 4.20], index=MONTHS[:3])
    new = pd.Series([4.25, 4.23, 4.20, 4.10], index=MONTHS)
    result = compare_with_saved(saved, new)
    assert list(result.index) == [MONTHS[1], MONTHS[3]]
