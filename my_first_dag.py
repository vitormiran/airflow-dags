from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

# Update "schedule_interval" to "schedule"
with DAG(
    dag_id="vitors_macbook_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None, # <--- FIXED HERE
    catchup=False,
) as dag:

    task_one = BashOperator(
        task_id="print_welcome",
        bash_command="echo 'Hello Vitor! This script is running inside Kubernetes!'",
    )

    task_two = BashOperator(
        task_id="check_date",
        bash_command="date",
    )

    task_one >> task_two