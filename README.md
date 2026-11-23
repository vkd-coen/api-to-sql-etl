# Simple ETL Pipeline (REST API → SQLite)

A beginner ETL pipeline in Python that extracts data from a REST API, transforms it with pandas, and loads it into a SQLite database.

## Pipeline steps
1. **Extract** – GET request to the JSONPlaceholder `/posts` endpoint; parses the JSON response.
2. **Transform** – loads the data into a pandas DataFrame, removes duplicates, fills missing titles, and adds a derived `title_length` column.
3. **Load** – writes the cleaned table to `ETL_pipeline.db` (table `cleaned_tables`).

## How to run
    python -m venv venv
    venv\Scripts\activate
    python -m pip install -r requirements.txt
    python simpleETL.py

## Tech stack
Python, requests, pandas, SQLite