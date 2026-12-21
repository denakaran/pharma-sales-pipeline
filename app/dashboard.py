"""Sales dashboard: reads the tables built by the pipeline."""
from pathlib import Path

import duckdb
import streamlit as st

DB_PATH = Path("data/processed/sales.duckdb")

st.set_page_config(page_title="Pharma Sales Dashboard", layout="wide")
st.title("Pharma Sales Dashboard (v2)")

if not DB_PATH.exists():
    st.error("No data yet. Run: bash run_pipeline.sh")
    st.stop()


def query(sql: str):
    """Run SQL against the database (read-only) and return a table."""
    with duckdb.connect(str(DB_PATH), read_only=True) as con:
        return con.sql(sql).df()


sales = query("SELECT * FROM sales")

# --- Filter (left sidebar) ---
regions = sorted(sales["region"].unique())
picked = st.sidebar.multiselect("Region", regions, default=regions)
filtered = sales[sales["region"].isin(picked)]
if filtered.empty:
    st.warning("Pick at least one region.")
    st.stop()

# --- Headline numbers ---
c1, c2, c3 = st.columns(3)
c1.metric("Revenue", f"{filtered['total_amount'].sum():,.0f}")
c2.metric("Orders", f"{len(filtered):,}")
c3.metric("Average order", f"{filtered['total_amount'].mean():,.0f}")

# --- Charts ---
st.subheader("Revenue by day")
st.line_chart(filtered.groupby("order_date")["total_amount"].sum())

left, right = st.columns(2)
left.subheader("Revenue by region")
left.bar_chart(filtered.groupby("region")["total_amount"].sum())
right.subheader("Revenue by product")
right.bar_chart(filtered.groupby("product")["total_amount"].sum())

# --- A report table straight from the SQL you wrote ---
st.subheader("Top 5 sales reps (all regions)")
st.dataframe(query("SELECT * FROM reporting.top_reps"), hide_index=True)