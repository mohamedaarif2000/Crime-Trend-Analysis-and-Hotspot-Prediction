from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from src.data_ingestion.load_data import load_crime_data

def ingestion():
    load_crime_data("data/sample/sample_crime_data.csv")

default_args = {
    'start_date': datetime(2024, 1, 1),
    'catchup': False
}

with DAG(
    dag_id='crime_hotspot_pipeline',
    schedule_interval='@daily',
    default_args=default_args
) as dag:

    task_ingest = PythonOperator(
        task_id='data_ingestion',
        python_callable=ingestion
    )
