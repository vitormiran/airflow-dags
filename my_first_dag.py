from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

# 1. Define the basic pipeline settings
with DAG(
    dag_id="vitors_macbook_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule_interval=None, # Only runs when we manually click play
    catchup=False,
) as dag:

    # 2. Define Task 1: Print a welcome message
    task_one = BashOperator(
        task_id="print_welcome",
        bash_command="echo 'Hello Vitor! This script is running inside Kubernetes!'",
    )

    # 3. Define Task 2: Check the system date
    task_two = BashOperator(
        task_id="check_date",
        bash_command="date",
    )

    # 4. Set the execution order (Task 1 must finish before Task 2 starts)
    task_one >> task_two