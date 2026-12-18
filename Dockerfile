# Start from an official, small Python image (same version you use locally)
FROM python:3.14-slim

# All following commands run inside /app in the container
WORKDIR /app

# Install dependencies first, so Docker can cache this step between builds
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the pipeline code
COPY simpleETL.py .

# Write the database to /data, a folder we'll share with your PC
ENV DB_PATH=/data/ETL_pipeline.db

# What runs when the container starts
CMD ["python", "simpleETL.py"]