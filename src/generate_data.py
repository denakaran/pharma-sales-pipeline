"""Generate fake daily pharma sales files into data/raw/."""
import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

RAW_DIR = Path("data/raw")
DAYS = 30
ROWS_PER_DAY = 50
random.seed(42)  # the same "random" data on every run

# Made-up products and prices (not real brands)
PRODUCTS = {
    "Cardiozen 10mg": 12.50,
    "Glucobal 500mg": 8.75,
    "Respiron Inhaler": 32.00,
    "Painex 200mg": 4.20,
    "Immunova 50mg": 55.00,
}
REGIONS = ["North", "South", "East", "West"]
REPS = ["Asha", "Ravi", "Meena", "Karthik", "Divya", "Sanjay"]


def make_day(day: date, start_id: int) -> pd.DataFrame:
    """Build one day's sales rows, including some bad data."""
    rows = []
    for i in range(ROWS_PER_DAY):
        product = random.choice(list(PRODUCTS))
        rows.append({
            "order_id": start_id + i,
            "order_date": day.isoformat(),
            "product": product,
            "region": random.choice(REGIONS),
            "sales_rep": random.choice(REPS),
            "quantity": random.randint(1, 100),
            "unit_price": PRODUCTS[product],
        })
    df = pd.DataFrame(rows)

    # Real source data is messy: add problems for the cleaning step
    seed = day.toordinal()
    df.loc[df.sample(frac=0.05, random_state=seed).index, "region"] = None  # missing values
    df.loc[df.sample(frac=0.03, random_state=seed + 1).index, "quantity"] = -5  # impossible values
    df = pd.concat([df, df.sample(2, random_state=seed + 2)])  # duplicate rows
    return df


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)  # like mkdir -p
    start = date.today() - timedelta(days=DAYS)
    order_id = 1
    for n in range(DAYS):
        day = start + timedelta(days=n)
        df = make_day(day, order_id)
        order_id += ROWS_PER_DAY
        df.to_csv(RAW_DIR / f"sales_{day.isoformat()}.csv", index=False)
    print(f"Created {DAYS} files in {RAW_DIR}/")


if __name__ == "__main__":
    main()