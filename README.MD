# 🚀 How to Run the Project

## 1. Open Project Folder

Open terminal in this project folder.

```bash
cd Real-time-E-commerce-Data-Pipeline-with-Kafka-Debezium-Airflow1
```

---

## 2. Start Docker Containers

```bash
docker compose up -d
```

Check containers

```bash
docker ps
```

---

## 3. Enable MySQL Local Infile

```bash
docker exec -it mysql mysql -uroot -proot123 -e SET GLOBAL local_infile = 1;
```

---

## 4. Create PostgreSQL Schemas

```bash
docker exec de_psql psql -U admin -d postgres -c CREATE SCHEMA IF NOT EXISTS staging;
```

```bash
docker exec de_psql psql -U admin -d postgres -c CREATE SCHEMA IF NOT EXISTS warehouse;
```

---

## 5. Import Dataset into MySQL

Create tables

```bash
docker exec -it mysql mysql --local-infile=1 -uadmin -padmin123 olist -e source tmpload_datasetolist.sql
```

Load data

```bash
docker exec -it mysql mysql --local-infile=1 -uroot -proot123 olist -e source tmpload_datasetload_data.sql
```

---

## 6. Configure Airflow Connections

Open Airflow UI

```text
httplocalhost8080
```

Then go to

```text
Admin → Connections
```

### MySQL Connection

 Field  Value 
------
 Conn Id  mysql 
 Conn Type  MySQL 
 Host  host.docker.internal 
 Schema  olist 
 Login  root 
 Password  root123 
 Port  3306 

### PostgreSQL Connection

 Field  Value 
------
 Conn Id  de_psql 
 Conn Type  Postgres 
 Host  host.docker.internal 
 Schema  postgres 
 Login  admin 
 Password  admin 
 Port  5433 

---

## 7. Run Airflow DAG

In Airflow UI

1. Open DAGs page
2. Enable the project DAG
3. Click Trigger DAG
4. Wait until all tasks are successful

---

## 8. Check PostgreSQL Tables

```bash
docker exec -it de_psql psql -U admin -d postgres
```

Check staging schema

```sql
dt staging.
```

Check warehouse schema

```sql
dt warehouse.
```

---

## 9. Open Power BI Dashboard

Open the `.pbix` file and refresh data from PostgreSQL.

PostgreSQL connection

```text
Host localhost
Port 5433
Database postgres
User admin
Password admin
```


# Project Architecture

![Architecture](image/product.jpg)

![Dashboard](image/sale.jpg)