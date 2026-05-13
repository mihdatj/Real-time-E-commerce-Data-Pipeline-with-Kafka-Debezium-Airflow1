from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.mysql.hooks.mysql import MySqlHook
from airflow.providers.postgres.hooks.postgres import PostgresHook

from mysql_operator import Mysql_Operator
from postgresql_operator import PostgresOperators






def extract_and_load_data_to_staging():
    # Kết nối MySQL
    source_operator = Mysql_Operator('mysql')
    # kết nối Postgessql
    staging_operator = PostgresOperators('de_psql')

    Tables = [
        "product_category_name_translation",
        "customers", 
        "sellers",
        "products",
        "orders",
        "order_items",
        "payments",
        "order_reviews",
        "geolocation"
    ]

    # Ghi sang Postgres
    for table in Tables:
        # trích xuất dữ liệu từ trong mysql
        df = source_operator.get_data_to_pd(f"SELECT * FROM {table}")

        # lưu dữ liệu thô vào trong schema publick trong Postgressql
        staging_operator.save_data_to_postgres(
            df,
            f"stg_{table}",
            schema = "staging",
            if_exists='replace'       
            )
        print(f"Đã trích xuất và lưu bảng {table} từ Mysql vào Postgressql public")
        