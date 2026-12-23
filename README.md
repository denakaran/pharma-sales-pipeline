# Pharma Sales Data Pipeline

A learning project: generate pharma sales data, clean it with Python,
load it into DuckDB, and show it on a dashboard.

**Live dashboard:** https://pharma-dashboard-8any.onrender.com

## Setup
```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

## Run the pipeline
```bash
bash run_pipeline.sh
```

## Run the dashboard locally
```bash
streamlit run app/dashboard.py --server.address localhost
```

## Run the tests
```bash
python -m pytest -v
```

## Query the database
```bash
python query.py "SHOW ALL TABLES"
```