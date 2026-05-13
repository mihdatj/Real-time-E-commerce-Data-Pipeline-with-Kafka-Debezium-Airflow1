include .env
export

.PHONY: all set_global create_schema mysql_create mysql_load

all: set_global mysql_create mysql_load create_schema

set_global:
	docker exec -it mysql mysql -uroot -p"${MYSQL_ROOT_PASSWORD}" -e "SET GLOBAL local_infile = 1;"

create_schema:
	docker exec de_psql psql -U "${POSTGRES_USER}" -d "${POSTGRES_DB}" -c "CREATE SCHEMA IF NOT EXISTS staging;"

mysql_create:
	docker exec -it mysql mysql --local-infile=1 -u"${MYSQL_USER}" -p"${MYSQL_PASSWORD}" ${MYSQL_DATABASE} -e "source /tmp/load_dataset/olist.sql"

mysql_load:
	docker exec -it mysql mysql --local-infile=1 -u"${MYSQL_USER}" -p"${MYSQL_PASSWORD}" ${MYSQL_DATABASE} -e "source /tmp/load_dataset/load_data.sql"