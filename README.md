# Pharma Sales Data Pipeline

A learning project: generate pharma sales data, clean it with Python,
load it into DuckDB, and show it on a dashboard.

## Setup
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt


## Run the pipeline
bash run_pipeline.sh
streamlit run app/dashboard.py --server.address localhost