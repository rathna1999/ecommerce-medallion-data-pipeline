# E-commerce Medallion Data Engineering Pipeline

## Project Overview

This project demonstrates an end-to-end e-commerce data engineering pipeline using Databricks, PySpark and Apache Airflow.

The pipeline processes customer and order datasets through the Medallion Architecture (Bronze, Silver and Gold) and creates analytical tables for business reporting.

## Architecture

CSV Source Data → Databricks → Bronze → Silver → Gold

Apache Airflow orchestrates the Databricks workflow.

## Technologies Used

- Python
- PySpark
- Databricks Free Edition
- Delta Lake
- Unity Catalog
- Apache Airflow 3.4.0
- SQL
- Git and GitHub

## Medallion Architecture

### Bronze Layer
- Reads customer and order CSV files.
- Adds ingestion timestamps and source-file metadata.
- Stores raw data as Delta tables.

### Silver Layer
- Handles missing values and data type conversions.
- Removes duplicate business records.
- Validates customer references.
- Separates invalid orders into a quarantine table.
- Creates calculated order amounts.

### Gold Layer
Creates business analytics tables:
- Customer sales
- Product sales
- Category sales
- Monthly sales
- Overall sales summary

## Airflow Orchestration

Airflow triggers the Databricks Job, which executes the three notebook tasks in sequence:

1. Bronze ingestion
2. Silver transformation
3. Gold analytics

## Project Structure

```text
databricks/
airflow/
sql/
datasets/
screenshots/
README.md
```

## Key Learning Outcomes

- Building PySpark ETL pipelines.
- Implementing Medallion Architecture.
- Working with Delta tables and Unity Catalog.
- Data cleaning, deduplication and validation.
- Creating analytical Gold tables.
- Orchestrating Databricks workflows using Apache Airflow.

## Note

Dataset files included in this repository, if any, are synthetic or anonymized practice data. Credentials and access tokens are not included.
