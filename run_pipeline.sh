#!/usr/bin/env bash
# Run the full pipeline: generate -> clean & load -> build reports
set -euo pipefail

python src/generate_data.py
python src/clean_load.py
python src/build_reports.py
echo "Pipeline finished."