
from datetime import datetime, timedelta

from airflow import DAG

from airflow.providers.databricks.operators.databricks import (
    DatabricksRunNowOperator
)

# Default configuration
default_args = {
    "owner": "rathna",
    "retries": 1,
    "retry_delay": timedelta(minutes=2)
}

# Create DAG
with DAG(
    dag_id="ecommerce_databricks_etl",

    default_args=default_args,

    description="E-commerce Bronze Silver Gold pipeline using Databricks",

    start_date=datetime(2026, 12, 14),

    # Start with manual execution for testing
    schedule=None,

    catchup=False,

    tags=[
        "Ecommerce",
        "PySpark",
        "Databricks",
        "Bronze",
        "Silver",
        "Gold",
        "ETL"
    ]

) as dag:

    run_databricks_job = DatabricksRunNowOperator(

        task_id="run_ecommerce_bronze_silver_gold",

        # Replace with your actual Databricks Job ID
        job_id=561226975579833,

        databricks_conn_id="databricks_default",

        wait_for_termination=True,

        polling_period_seconds=30
    )
