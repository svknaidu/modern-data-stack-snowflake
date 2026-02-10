from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.google.cloud.transfers.local_to_gcs import LocalFilesystemToGCSOperator
from airflow.providers.snowflake.transfers.gcs_to_snowflake import GCSToSnowflakeOperator
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'data_engineer',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='snowflake_automated_elt',
    default_args=default_args,
    start_date=datetime(2025, 1, 1),
    schedule_interval='@daily',  # Matches "Automated the daily workflow"
    catchup=False
) as dag:

    # Step 1: Simulate uploading raw data to GCS
    upload_file = LocalFilesystemToGCSOperator(
        task_id='upload_data_to_gcs',
        src='/opt/airflow/data/sales_data.json',
        dst='raw/sales_data.json',
        bucket='my-data-lake-bucket',
    )

    # Step 2: Load JSON from GCS to Snowflake (Raw Layer)
    load_to_snowflake = GCSToSnowflakeOperator(
        task_id='gcs_to_snowflake_raw',
        bucket_name='my-data-lake-bucket',
        prefix='raw/sales_data.json',
        snowflake_conn_id='snowflake_default',
        warehouse='COMPUTE_WH',
        database='RAW_DB',
        schema='PUBLIC',
        table='SALES_JSON',
        file_format='TYPE = JSON', # Handling Semi-structured data
    )

    # Step 3: Run dbt to transform Raw -> Star Schema
    # "Implemented data transformations using dbt"
    dbt_run = BashOperator(
        task_id='dbt_run',
        bash_command='cd /opt/airflow/dbt_project && dbt run --profiles-dir .'
    )

    # Step 4: Run dbt tests for data quality
    # "Ensured data quality with automated schema and null checks"
    dbt_test = BashOperator(
        task_id='dbt_test',
        bash_command='cd /opt/airflow/dbt_project && dbt test --profiles-dir .'
    )

    # Dependency Chain
    upload_file >> load_to_snowflake >> dbt_run >> dbt_test