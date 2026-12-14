"""Run every SQL file in sql/ (in name order) against the DuckDB database."""
from pathlib import Path

import duckdb

DB_PATH = Path("data/processed/sales.duckdb")
SQL_DIR = Path("sql")


def main():
    if not DB_PATH.exists():
        raise SystemExit("Database not found. Run src/clean_load.py first.")
    with duckdb.connect(str(DB_PATH)) as con:
        for sql_file in sorted(SQL_DIR.glob("*.sql")):
            print(f"Running {sql_file.name}")
            con.execute(sql_file.read_text())
        print(con.sql(
            "SELECT schema_name, table_name, estimated_size AS rows "
            "FROM duckdb_tables() ORDER BY 1, 2"
        ))


if __name__ == "__main__":
    main()