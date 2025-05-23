from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import os

# Define the default arguments
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
dag = DAG(
    'reddit_analytics_pipeline',
    default_args=default_args,
    description='Reddit Analytics Pipeline: Extraction, stockage et analyse locale des données Reddit',
    schedule_interval=timedelta(days=1),
    catchup=False
)

# Define the tasks
def extract_reddit_data(**kwargs):
    execution_date = kwargs['execution_date']
    date_str = execution_date.strftime('%Y%m%d')
    
    # Get the path to the extraction script
    script_path = os.path.join(os.path.dirname(__file__), '..', 'extraction', 'extract_reddit_etl.py')
    
    # Run the extraction script
    os.system(f'python {script_path} {date_str}')

def load_to_postgres(**kwargs):
    execution_date = kwargs['execution_date']
    date_str = execution_date.strftime('%Y%m%d')
    
    # Get the path to the load script
    script_path = os.path.join(os.path.dirname(__file__), '..', 'extraction', 'load_postgres_etl.py')
    
    # Run the load script
    os.system(f'python {script_path} {date_str}')

# Create the tasks
extract_task = PythonOperator(
    task_id='extract_reddit_data',
    python_callable=extract_reddit_data,
    provide_context=True,
    dag=dag,
)

load_task = PythonOperator(
    task_id='load_to_postgres',
    python_callable=load_to_postgres,
    provide_context=True,
    dag=dag,
)

# Set the task dependencies
extract_task >> load_task 