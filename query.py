"""Run SQL against the project database.
Usage:  python query.py "SELECT * FROM sales LIMIT 5"
"""
import sys

import duckdb

sql = " ".join(sys.argv[1:]) or "SHOW ALL TABLES"
con = duckdb.connect("data/processed/sales.duckdb", read_only=True)
print(con.sql(sql))