
# ⚙️ Reusable ETL Framework

A modular, fault-tolerant ETL framework built using Python to extract, validate, transform, and load data from CSV files and REST APIs.

The framework is designed to demonstrate practical Data Engineering concepts, including schema validation, data quality checks, incremental loading, idempotency, retries, backfills, and execution logging.

---

## 🚀 Project Overview

This project implements a reusable ETL architecture that can process structured data from multiple sources.

Instead of building separate pipelines for every dataset, the framework provides reusable modules for extraction, validation, transformation, and loading.

### Key Features

- 📥 CSV and REST API extraction
- 🔍 Schema validation
- 🧹 Data cleaning and transformation
- 📊 Data quality checks
- 📦 CSV and Parquet storage
- 🔄 Full and incremental loading
- ♻️ Idempotent data loading
- 🔁 Retry mechanism with exponential backoff
- 📅 Historical data backfills
- 📝 Centralized logging
- 🛡️ Exception handling
- ⚡ Automated testing with Pytest
- ⚙️ Environment-based configuration

---

## 🏗️ Architecture

![architecture](images/arc.png)

### Pipeline Execution Flow

1. Extract data from CSV or REST APIs.
2. Validate the incoming schema.
3. Check primary keys and data quality.
4. Clean and transform the data.
5. Perform final validation.
6. Load data into CSV or Parquet storage.
7. Log execution status and failures.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Requests | REST API extraction |
| PyArrow | Parquet processing |
| SQLAlchemy | Database integration foundation |
| Python-dotenv | Environment configuration |
| Logging | Pipeline monitoring |
| Pytest | Automated testing |

---

## 📂 Project Structure

```text
reusable-etl-framework/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── archive/
│
├── pipeline/
│   ├── config.py
│   ├── logger.py
│   ├── retry.py
│   ├── extract.py
│   ├── validate.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
│
├── tests/
│   ├── test_extract.py
│   ├── test_validate.py
│   ├── test_transform.py
│   └── test_load.py
│
├── docs/
│   └──  etl-vs-elt.md
│   
│
├── logs/
│   └──pipeline.log
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/dhyeysavalia01/reusable-etl-framework

cd reusable-etl-framework
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

macOS/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

Example:

```env
SOURCE_TYPE=api

API_URL=https://jsonplaceholder.typicode.com/users

CSV_FILE=data/raw/users.csv

OUTPUT_FORMAT=parquet

LOAD_MODE=incremental

PRIMARY_KEY=id

REQUIRED_COLUMNS=id,name,username,email

LOG_LEVEL=INFO

MAX_RETRIES=3
```

---

## ▶️ Running the Pipeline

### Default Execution

```bash
python -m pipeline.main
```

### CSV Extraction

```bash
python -m pipeline.main \
    --source-type csv \
    --source data/raw/users.csv \
    --load-mode full
```

### API Extraction

```bash
python -m pipeline.main \
    --source-type api \
    --source https://jsonplaceholder.typicode.com/users \
    --load-mode incremental
```

### Full Loading

```bash
python -m pipeline.main --load-mode full
```

### Incremental Loading

```bash
python -m pipeline.main --load-mode incremental
```

---

## 🔄 Loading Strategies

### Full Load

Replaces the existing destination dataset with the incoming dataset.

Useful when:
- Processing complete snapshots.
- Rebuilding a destination dataset.
- Performing a complete refresh.

### Incremental Load

Combines existing records with incoming records.

The framework uses a primary key to identify records.

If a record already exists, the incoming record replaces the existing record.

Useful when:
- Processing newly received records.
- Updating existing records.
- Avoiding duplicate records.

---

## ♻️ Idempotency

The framework implements idempotent file loading using primary-key-based deduplication.

Running the same incremental load repeatedly does not increase the number of records.

Example:

Initial dataset:

| ID | Name |
|---|---|
| 1 | John |
| 2 | Jane |

Incoming dataset:

| ID | Name |
|---|---|
| 2 | Jane Updated |
| 3 | Alex |

Final dataset:

| ID | Name |
|---|---|
| 1 | John |
| 2 | Jane Updated |
| 3 | Alex |

---

## 🔁 Retry Mechanism

The framework uses exponential backoff to handle temporary API failures.

Example:

| Attempt | Waiting Time |
|---|---|
| 1 | 2 seconds |
| 2 | 4 seconds |
| 3 | Failure raised |

The retry mechanism helps handle temporary network and server failures.

---

## 📅 Historical Backfills

The framework supports filtering records by a specified date range.

Example:

```bash
python -m pipeline.main \
    --source-type csv \
    --source data/raw/weather.csv \
    --start-date 2026-12-01 \
    --end-date 2026-12-04 \
    --date-column date \
    --load-mode incremental
```

The end date is exclusive.

For example, this command processes records from December 1 through December 3.

---

## 📊 Data Quality Checks

The validation module performs:

- Required-column validation.
- Empty dataset validation.
- Primary-key validation.
- Null primary-key detection.
- Duplicate primary-key detection.
- Missing-value reporting.

The transformation module performs:

- Column-name standardization.
- Duplicate removal.
- Missing-value handling.
- Date conversion.
- Primary-key deduplication.

---

## 📝 Logging

Pipeline execution is recorded in:

```text
logs/pipeline.log
```

Example:

```text
2026-12-07 10:00:00 | INFO | ETL | Pipeline started

2026-12-07 10:00:02 | INFO | ETL | Extraction completed

2026-12-07 10:00:03 | INFO | ETL | Validation successful

2026-12-07 10:00:04 | INFO | ETL | Transformation completed

2026-12-07 10:00:05 | INFO | ETL | Loading completed

2026-12-07 10:00:05 | INFO | ETL | Pipeline completed successfully
```

---

## 🧪 Testing

Run automated tests:

```bash
pytest -v
```

The test suite covers:

- CSV extraction.
- Missing files.
- Empty datasets.
- Schema validation.
- Primary-key validation.
- Duplicate detection.
- Data transformation.
- Date filtering.
- Full loading.
- Incremental loading.
- Idempotency.
- Invalid loading modes.

---

## 📦 Output

Processed datasets are stored in:

```text
data/processed/
```

Supported formats:

- CSV
- Parquet

Logs are stored in:

```text
logs/pipeline.log
```

---

## 📚 Engineering Concepts Implemented

| Concept | Implementation |
|---|---|
| ETL | Modular extraction, transformation and loading |
| ELT | Documented architectural alternative |
| Batch Processing | Dataset-based pipeline execution |
| Full Load | Destination replacement |
| Incremental Load | Primary-key-based merging |
| Idempotency | Duplicate prevention |
| Retries | Exponential backoff |
| Backfills | Historical date-range processing |
| Schema Validation | Required-column checks |
| Data Quality | Null and duplicate checks |
| Logging | Centralized execution logs |
| Error Handling | Exception handling and failure tracking |

---

## 🔮 Future Improvements

- PostgreSQL/MySQL destination integration.
- Cloud storage integration using AWS S3.
- Azure Data Lake Storage integration.
- Airflow-based workflow orchestration.
- Pipeline scheduling.
- Data lineage tracking.
- Monitoring dashboard.
- Dead-letter storage for rejected records.
- Incremental extraction using watermarks.
- Automated data-quality reporting.

---

## 🎯 Learning Outcomes

Through this project, the following Data Engineering skills are demonstrated:

1. Designing modular ETL architectures.
2. Extracting data from APIs and files.
3. Implementing schema validation.
4. Performing data transformation using Pandas.
5. Managing full and incremental loads.
6. Building idempotent data pipelines.
7. Handling failures and retries.
8. Processing historical data.
9. Implementing logging and testing.
10. Organizing reusable Python applications.

---

**Project:** Reusable ETL Framework

**Domain:** Data Engineering

**Language:** Python

**Focus:** Reliability, Reusability and Fault Tolerance
