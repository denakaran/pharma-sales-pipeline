"""Extract raw sales files, clean them, and load them into DuckDB."""
from pathlib import Path

import duckdb
import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
DB_PATH = PROCESSED_DIR / "sales.duckdb"


def extract() -> pd.DataFrame:
    """E: read every raw file into one table."""
    files = sorted(RAW_DIR.glob("sales_*.csv"))
    if not files:
        raise SystemExit("No raw files found. Run src/generate_data.py first.")
    df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)
    print(f"Extract:   {len(files)} files, {len(df)} rows")
    return df


def transform(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """T: fix the messy data and add a total column."""
    before = len(df)
    df = df.drop_duplicates()
    print(f"Transform: removed {before - len(df)} duplicate rows")

    bad = df[df["quantity"] <= 0]           # impossible quantities
    df = df[df["quantity"] > 0].copy()
    print(f"           rejected {len(bad)} rows with quantity <= 0")

    missing = df["region"].isna().sum()
    df["region"] = df["region"].fillna("Unknown")
    print(f"           filled {missing} missing regions with 'Unknown'")

    df["order_date"] = pd.to_datetime(df["order_date"]).dt.date
    df["total_amount"] = (df["quantity"] * df["unit_price"]).round(2)
    return df, bad


def load(clean: pd.DataFrame, bad: pd.DataFrame) -> None:
    """L: save clean rows to DuckDB and bad rows to a CSV for review."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    bad.to_csv(PROCESSED_DIR / "rejected_rows.csv", index=False)
    with duckdb.connect(str(DB_PATH)) as con:
        con.register("clean_df", clean)
        con.execute("CREATE OR REPLACE TABLE sales AS SELECT * FROM clean_df")
        count = con.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
    print(f"Load:      {count} rows into table 'sales' in {DB_PATH}")


def main():
    raw = extract()
    clean, bad = transform(raw)
    load(clean, bad)


if __name__ == "__main__":
    main()