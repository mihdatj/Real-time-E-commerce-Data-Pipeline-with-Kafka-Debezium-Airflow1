from airflow.providers.mysql.hooks.mysql import MySqlHook
import logging

class Mysql_Operator:
    def __init__(self, conn_id ):
        try:
            self.conn_id = conn_id
            self.mysqlhook = MySqlHook(mysql_conn_id=self.conn_id)
            self.mysql_conn = self.mysqlhook.get_conn()
        except:
            logging.error(f"Can't connect to {conn_id} database")
    
    def get_data_to_pd(self, query):
        return self.mysqlhook.get_pandas_df(query)
    
    def excute_query(self, query):
        try:
            cur = self.mysql_conn.cursor()
            cur.execute(query)
            self.mysql_conn.commit()
        except:
            logging.ERROR(f"cant execute query: {query}")