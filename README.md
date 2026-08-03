# S3 to Snowflake ETL Pipeline

A modern Python ETL project that reads **Parquet** files from an **Amazon S3 Data Lake** and loads them into **Snowflake** using `awswrangler` and the Snowflake Python Connector.

---

## 📖 Overview

This project demonstrates an end-to-end data engineering pipeline that:

- Reads Parquet datasets from Amazon S3
- Loads data into a Pandas DataFrame
- Connects to Snowflake
- Automatically creates destination tables
- Loads data efficiently using `write_pandas()`
- Uses **uv** for dependency management
- Uses **AWS CLI** credentials configured with `aws configure`

---

## 🏗️ Architecture

```text
                Amazon S3
        (Gold Layer - Parquet Files)
                     │
                     ▼
          awswrangler.read_parquet()
                     │
                     ▼
             Pandas DataFrame
                     │
                     ▼
        Snowflake Python Connector
                     │
                     ▼
              write_pandas()
                     │
                     ▼
              Snowflake Tables
```

---

## 📁 Project Structure

```text
s3-snowflake/
│
├── pyproject.toml
├── uv.lock
├── .env
├── README.md
│
└── src/
    └── s3_to_snowflake/
        ├── __init__.py
        ├── config.py
        ├── loader.py
        ├── main.py
        ├── s3_reader.py
        └── snowflake.py
```

---

## 🚀 Technologies Used

- Python 3.14
- uv
- AWS CLI
- awswrangler
- Pandas
- PyArrow
- Snowflake Connector for Python

---

## 📋 Prerequisites

Before running this project, ensure you have:

- Python 3.14+
- uv installed
- AWS CLI installed
- Snowflake account
- Access to the S3 bucket
- Snowflake Warehouse
- Snowflake Database

---

## 🔧 Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/s3-snowflake.git
cd s3-snowflake
```

Install dependencies:

```bash
uv sync
```

---

## ☁️ Configure AWS

Configure AWS credentials.

```bash
aws configure
```

Example:

```text
AWS Access Key ID: ****************
AWS Secret Access Key: ****************
Default region name: eu-west-2
Default output format: json
```

Verify the credentials:

```bash
aws sts get-caller-identity
```

Expected output:

```json
{
  "UserId": "...",
  "Account": "...",
  "Arn": "arn:aws:iam::..."
}
```

---

## ❄️ Configure Snowflake

Create a `.env` file.

```env
SNOWFLAKE_USER=YOUR_USERNAME
SNOWFLAKE_PASSWORD=YOUR_PASSWORD
SNOWFLAKE_ACCOUNT=YOUR_ACCOUNT
SNOWFLAKE_WAREHOUSE=COMPUTE_WH
SNOWFLAKE_DATABASE=MIMIC
SNOWFLAKE_SCHEMA=PUBLIC
SNOWFLAKE_ROLE=ACCOUNTADMIN
```

---

## 🗄️ Create Database

Execute the following SQL:

```sql
CREATE DATABASE MIMIC;

USE DATABASE MIMIC;

CREATE SCHEMA PUBLIC;
```

Verify the warehouse:

```sql
SHOW WAREHOUSES;
```

Resume the warehouse if required:

```sql
ALTER WAREHOUSE COMPUTE_WH RESUME;
```

---

## 📂 S3 Data Lake

The project reads data from:

```text
s3://mimicmedical-data-lake/gold/
```

Datasets available:

| Dataset | Description |
|----------|-------------|
| dim_patient | Patient dimension |
| dim_diagnosis | Diagnosis dimension |
| dim_procedure | Procedure dimension |
| fact_admissions | Admissions fact table |
| fact_diagnoses | Diagnoses fact table |
| fact_procedures | Procedures fact table |

---

## ▶️ Running the Application

Run the ETL pipeline:

```bash
uv run python -m s3_to_snowflake.main
```

Example output:

```text
Reading s3://mimicmedical-data-lake/gold/dim_patient/

Success: True
Rows loaded: 100
Chunks: 1
```

---

## 🔍 Verify Data in Snowflake

```sql
SELECT *
FROM DIM_PATIENT
LIMIT 10;
```

Count rows:

```sql
SELECT COUNT(*)
FROM DIM_PATIENT;
```

---

## ⚙️ How It Works

### Step 1

Read Parquet files from Amazon S3.

```python
df = read_table("dim_patient")
```

### Step 2

Connect to Snowflake.

```python
conn = get_connection()
```

### Step 3

Load the DataFrame.

```python
load_dataframe(df, "DIM_PATIENT")
```

Internally, `write_pandas()`:

- Uploads the DataFrame to a temporary Snowflake stage
- Automatically creates the table (if enabled)
- Bulk loads the data using the Snowflake `COPY INTO` command

---

## 📊 Current Pipeline

```text
Read S3 Parquet
        │
        ▼
Pandas DataFrame
        │
        ▼
Snowflake Connection
        │
        ▼
write_pandas()
        │
        ▼
Snowflake Table
```

---

## 📌 Future Enhancements

- Load all Gold tables automatically
- Incremental data loading
- Configuration using Pydantic Settings
- Logging
- Retry mechanism
- Error handling
- Unit tests with pytest
- Ruff linting
- MyPy type checking
- GitHub Actions
- Docker support
- Airflow orchestration
- dbt transformations
- Data validation with Great Expectations

---

## 📚 Useful Commands

Install dependencies:

```bash
uv sync
```

Run the application:

```bash
uv run python -m s3_to_snowflake.main
```

Update dependencies:

```bash
uv lock
uv sync
```

Check AWS credentials:

```bash
aws sts get-caller-identity
```

---

## 📈 Possible Improvements

Instead of reading the data into Pandas, Snowflake can load Parquet files directly from S3 using:

- External Stages
- Storage Integrations
- `COPY INTO`

That approach is more scalable for production workloads.

---

## 👨‍💻 Author

**Umesh Uddar**

Data Engineering Learning Project

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgements

- Amazon Web Services (AWS)
- Snowflake
- awswrangler
- Pandas
- Python Community