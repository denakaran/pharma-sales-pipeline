"""Tests for the cleaning step in src/clean_load.py."""
import pandas as pd

from clean_load import transform


def sample_raw() -> pd.DataFrame:
    """A tiny, hand-made raw table with one example of each problem."""
    cols = ["order_id", "order_date", "product", "region", "sales_rep", "quantity", "unit_price"]
    rows = [
        (1, "2026-12-01", "Painex 200mg",  "North", "Asha",  10, 4.20),
        (1, "2026-12-01", "Painex 200mg",  "North", "Asha",  10, 4.20),   # duplicate
        (2, "2026-12-01", "Painex 200mg",  None,    "Ravi",   5, 4.20),   # missing region
        (3, "2026-12-02", "Immunova 50mg", "East",  "Meena", -5, 55.00),  # bad quantity
    ]
    return pd.DataFrame(rows, columns=cols)


def test_removes_duplicates():
    clean, _ = transform(sample_raw())
    assert clean["order_id"].is_unique


def test_rejects_bad_quantities():
    clean, bad = transform(sample_raw())
    assert (clean["quantity"] > 0).all()
    assert list(bad["order_id"]) == [3]


def test_fills_missing_region():
    clean, _ = transform(sample_raw())
    assert clean["region"].notna().all()
    assert "Unknown" in set(clean["region"])


def test_total_amount():
    clean, _ = transform(sample_raw())
    row = clean[clean["order_id"] == 1].iloc[0]
    assert row["total_amount"] == 42.0   # 10 x 4.20