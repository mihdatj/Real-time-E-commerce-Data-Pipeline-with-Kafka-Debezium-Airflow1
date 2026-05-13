#!/bin/bash
set -e

echo "=== Kiểm tra biến môi trường ==="
: "${MYSQL_ROOT_PASSWORD:?}"
: "${MYSQL_DATABASE:?}"
: "${POSTGRES_USER:?}"
: "${POSTGRES_PASSWORD:?}"
: "${POSTGRES_DB:?}"

echo "=== Bật local_infile trong MySQL ==="
mysql -h mysql -P 3306 -u root -p"${MYSQL_ROOT_PASSWORD}" \
-e "SET GLOBAL local_infile = 1;"

echo "=== Tạo schema staging ==="
PGPASSWORD="${POSTGRES_PASSWORD}" psql -h de_psql -U "${POSTGRES_USER}" -d "${POSTGRES_DB}" \
-c "CREATE SCHEMA IF NOT EXISTS staging;"

echo "=== Tạo schema warehouse ==="
PGPASSWORD="${POSTGRES_PASSWORD}" psql -h de_psql -U "${POSTGRES_USER}" -d "${POSTGRES_DB}" \
-c "CREATE SCHEMA IF NOT EXISTS warehouse;"

echo "=== Load dữ liệu ==="
mysql --local-infile=1 -h mysql -P 3306 -u root -p"${MYSQL_ROOT_PASSWORD}" "${MYSQL_DATABASE}" \
< /opt/airflow/load_dataset/olist.sql

mysql --local-infile=1 -h mysql -P 3306 -u root -p"${MYSQL_ROOT_PASSWORD}" "${MYSQL_DATABASE}" \
< /opt/airflow/load_dataset/load_data.sql

echo "=== DONE ==="