# Automated Modern Data Stack: Snowflake, Airflow & dbt

## Project Overview
This project implements an end-to-end **ELT (Extract, Load, Transform)** pipeline. It automates the ingestion of semi-structured data (JSON) from **Google Cloud Storage (GCS)** into **Snowflake**, followed by data transformation using **dbt** into a Star Schema for analytics.

## Architecture
1. **Ingest:** Raw JSON data is uploaded to GCS.
2. **Load:** Apache Airflow triggers a load from GCS to Snowflake Raw tables.
3. **Transform:** dbt models clean the data and structure it into Fact/Dimension tables.
4. **Quality:** Automated dbt tests ensure schema validation and null checks.

## Tech Stack
* **Orchestration:** Apache Airflow (Python 3.12)
* **Data Warehouse:** Snowflake
* **Transformation:** dbt (Data Build Tool)
* **Cloud Storage:** Google Cloud Storage (GCS)
* **Language:** SQL, Python

## 📂 Project Structure
```text
modern-data-stack-snowflake/
├── dags/                  # Airflow DAGs for orchestration
│   └── elt_pipeline.py    # Main pipeline logic
├── dbt_project/           # dbt Transformation Layer
│   ├── models/            # SQL Models (Staging & Marts)
│       ├── staging/       # SQL Models (Staging) for Raw Tables
│       ├── marts/         # SQL Models (Marts) for Star Schema
│       └── schema.yml     # Data Quality Tests (Unique/Not Null)
│   └── dbt_project.yml    # dbt Configuration
├── scripts/               # Helper scripts (e.g., GCS uploaders)
├── profiles.yml.template  # Template for connection credentials
└── requirements.txt       # Python dependencies
```

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Copy `profiles.yml.template` to `~/.dbt/profiles.yml` and configure Snowflake credentials in `~/.dbt/profiles.yml`.
3. Trigger the Airflow DAG to start the pipeline.