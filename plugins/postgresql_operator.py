from airflow.providers.postgres.hooks.postgres import PostgresHook
import logging


class PostgresOperators:
    def __init__(self, conn_id):
        self.conn_id = conn_id
        self.hook = PostgresHook(postgres_conn_id=self.conn_id)

    def get_connection(self):
        return self.hook.get_conn()
    
    def get_data_to_pd(self, query):
        return self.hook.get_pandas_df(query)
    
    def save_data_to_postgres(self, df, table_name, schema = 'public', if_exists = 'replace'):
        conn = self.hook.get_uri()
        engine = self.hook.get_sqlalchemy_engine()
        df.to_sql(table_name, engine, schema=schema, if_exists=if_exists, index=False)

    def execute_query(self, query):
        return self.hook.run(query)