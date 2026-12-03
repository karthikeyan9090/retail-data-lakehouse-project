# Retail Sales Analytics Airflow DAG
from airflow import DAG
from airflow.operators.empty import EmptyOperator
from datetime import datetime

with DAG(
    dag_id="retail_sales_pipeline",
    start_date=datetime(2024,1,1),
    schedule="@daily",
    catchup=False
) as dag:

    start = EmptyOperator(task_id="start")
    bronze = EmptyOperator(task_id="bronze_load")
    silver = EmptyOperator(task_id="silver_transform")
    gold = EmptyOperator(task_id="gold_transform")
    snowflake = EmptyOperator(task_id="snowflake_load")

    start >> bronze >> silver >> gold >> snowflake
