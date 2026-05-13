import json
import requests
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
from airflow.utils.task_group import TaskGroup


from extract_data import extract_and_load_data_to_staging
from transform_dim_customers import transform_dim_customers
from transform_dim_products import transform_dim_products
from transform_dim_sellers import transform_dim_sellers
from transform_dim_geolocation import transform_dim_geolocation
from transform_dim_dates import transform_dim_dates
from transform_dim_payments import transform_dim_payments
from transform_fact_orders import transform_fact_orders




default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2024, 10, 26),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 0,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id = 'mysql_to_postgres',
    start_date=datetime(2024, 1, 1),
    schedule_interval = "0 7,17 * * *",
    catchup=False
) as dag:

    # Task Extract
    with TaskGroup("Extract") as extract_group:
        extract_task = PythonOperator(
            task_id = "extract_and_load_data_to_staging",
            python_callable = extract_and_load_data_to_staging,
        )
    
    # Task Connects
    with TaskGroup("Connect") as connect_group:
        connect_mysql_task = BashOperator(
            task_id = 'Connect_to_mysql',
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/mysql-source.json'
        )

        connect_postgres_task = BashOperator(
            task_id = "Connect_to_postgres-sink-customers",
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/postgres-sink-customers.json'
        )

        connect_postgres_task = BashOperator(
            task_id = "Connect_to_postgres-sink-geolocation",
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/postgres-sink-geolocation.json'
        )

        connect_postgres_task = BashOperator(
            task_id = "Connect_to_postgres-sink-order_items",
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/postgres-sink-order_items.json'
        )

        connect_postgres_task = BashOperator(
            task_id = "Connect_to_postgres-sink-order_reviews",
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/postgres-sink-order_reviews.json'
        )

        connect_postgres_task = BashOperator(
            task_id = "Connect_to_postgres-sink-orders",
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/postgres-sink-orders.json'
        )

        connect_postgres_task = BashOperator(
            task_id = "Connect_to_postgres-sink-payments",
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/postgres-sink-payments.json'
        )

        connect_postgres_task = BashOperator(
            task_id = "Connect_to_postgres-sink-product_category_name_translation",
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/postgres-sink-product_category_name_translation.json'
        )

        connect_postgres_task = BashOperator(
            task_id = "Connect_to_postgres-sink-products",
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/postgres-sink-products.json'
        )

        connect_postgres_task = BashOperator(
            task_id = "Connect_to_postgres-sink-sellers",
            bash_command = 'curl -X POST http://host.docker.internal:8083/connectors  -H "Content-Type: application/json"  -d @/opt/airflow/connectors/postgres-sink-sellers.json'
        )

    # Task Group Transform
    with TaskGroup("transform") as transform_group:
        task_dim_customers = PythonOperator(
            task_id='transform_dim_customers',
            python_callable=transform_dim_customers,
        )
        
        task_dim_products = PythonOperator(
            task_id='transform_dim_products',
            python_callable=transform_dim_products,
        )
        
        task_dim_sellers = PythonOperator(
            task_id='transform_dim_sellers',
            python_callable=transform_dim_sellers,
        )
        
        task_dim_geolocation = PythonOperator(
            task_id='transform_dim_geolocation',
            python_callable=transform_dim_geolocation,
        )
        
        task_dim_dates = PythonOperator(
            task_id='transform_dim_dates',
            python_callable=transform_dim_dates,
        )
        
        task_dim_payments = PythonOperator(
            task_id='transform_dim_payments',
            python_callable=transform_dim_payments,
        )

    # Task Group Load
    with TaskGroup("load") as load_group:
        task_fact_orders = PythonOperator(
            task_id='transform_fact_orders',
            python_callable=transform_fact_orders,
        )

        
    # thiết lập dependencies
    extract_group >> connect_group >> transform_group >> load_group
