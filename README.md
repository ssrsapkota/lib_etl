# Library Analytics ETL Pipeline

This project is a modular PySpark ETL pipeline for library transaction analytics. It extracts data from a CSV, transforms and aggregates it, and loads the results into a PostgreSQL database.

## Features
- **extract.py**: Reads `library_transactions.csv` into a Spark DataFrame with schema enforcement.
- **transform.py**: Cleans, deduplicates, and computes overdue days and late fees.
- **load.py**: Aggregates by book and loads both raw and summary data into PostgreSQL tables.
- **execute.py**: Orchestrates the ETL, sets up the database, and manages logging.

## Requirements
- Python 3.8+
- PySpark
- psycopg2-binary
- PostgreSQL (running locally or accessible)
- PostgreSQL JDBC driver (e.g., `postgresql-42.7.7.jar`)

## Setup
1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Download the PostgreSQL JDBC driver from https://jdbc.postgresql.org/download.html and place it in a known location (update `JAR_PATH` in `execute.py`).
3. Ensure your PostgreSQL server is running and credentials in `execute.py` are correct.
4. Place your `library_transactions.csv` in the project directory (or update `CSV_PATH`).

## Running the Pipeline
You can run the ETL pipeline with Spark:
```bash
spark-submit --jars /path/to/postgresql-42.7.7.jar execute.py
```
Or for debugging:
```bash
python execute.py
```

## Output
- Raw data is loaded into the `library_raw` table.
- Aggregated summary is loaded into the `library_summary` table.
- Logs are written to `library_etl.log`.

## License
MIT
