# 1. Start from a small Linux image that already has Python 3.13
FROM python:3.13-slim

# 2. Work inside /app in the container
WORKDIR /app

# 3. Install packages first (Docker caches this step if requirements don't change)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the project code
COPY . .

# 5. Build the data so the dashboard has something to show
RUN bash run_pipeline.sh

# 6. The dashboard listens on port 8501
EXPOSE 8501

# 7. The command that runs when the container starts
CMD ["streamlit", "run", "app/dashboard.py", "--server.address=0.0.0.0", "--server.port=8501"]