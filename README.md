# retail-data-lakehouse-project
# Retail Sales Analytics Platform

## Overview

The Retail Sales Analytics Platform is an end-to-end cloud data engineering project designed to demonstrate modern data lakehouse and data warehousing practices using Azure, Databricks, Apache Airflow, and Snowflake.

The platform ingests retail datasets from multiple sources, processes the data through a Medallion Architecture (Bronze, Silver, Gold), orchestrates workflows using Apache Airflow, and loads curated datasets into Snowflake for analytics and reporting.

This project showcases real-world Data Engineering concepts such as data ingestion, data transformation, workflow orchestration, data quality validation, dimensional modeling, and business intelligence.

---

## Business Problem

Retail organizations generate data across multiple business domains including:

- Customers
- Products
- Sales Transactions
- Inventory
- Stores

Business users require:

- Daily sales reporting
- Top-selling product analysis
- Customer purchase behavior insights
- Inventory management reporting
- Store performance analytics

The goal of this project is to build a scalable cloud-based data platform capable of transforming raw retail data into analytics-ready datasets.

---

# Architecture

```text
          Source Data
      (CSV / JSON Files)
                |
                v
     Azure Data Factory (ADF)
                |
                v
       ADLS Gen2 Bronze Layer
                |
                v
      Azure Databricks (PySpark)
                |
                v
       ADLS Gen2 Silver Layer
                |
                v
     Business Transformations
                |
                v
        ADLS Gold Layer
                |
                v
       Apache Airflow DAGs
                |
                v
      Snowflake Data Warehouse
                |
                v
         Power BI Dashboard
```

---

## Technology Stack

| Category | Technology |
|-----------|------------|
| Cloud Platform | Microsoft Azure |
| Data Ingestion | Azure Data Factory |
| Storage | Azure Data Lake Storage Gen2 |
| Data Processing | Azure Databricks |
| Programming | Python, PySpark |
| Workflow Orchestration | Apache Airflow |
| Data Warehouse | Snowflake |
| Lakehouse Format | Delta Lake |
| Query Language | SQL |
| Reporting | Power BI |
| Version Control | Git & GitHub |

---

## Dataset

This project uses publicly available retail datasets containing:

### Customers

- Customer ID
- Customer Name
- Gender
- Age
- Region

### Products

- Product ID
- Product Name
- Category
- Price

### Stores

- Store ID
- Store Name
- Location

### Inventory

- Product ID
- Available Quantity
- Warehouse

### Sales

- Transaction ID
- Customer ID
- Product ID
- Store ID
- Quantity
- Sales Amount
- Transaction Date

---

## Project Structure

```text
retail-sales-analytics-platform
│
├── datasets
│   ├── customers.csv
│   ├── products.csv
│   ├── stores.csv
│   ├── inventory.csv
│   └── sales.csv
│
├── adf
│   └── retail_ingestion_pipeline.json
│
├── databricks
│   ├── bronze_load.py
│   ├── silver_transform.py
│   └── gold_transform.py
│
├── airflow
│   └── retail_pipeline_dag.py
│
├── snowflake
│   ├── create_tables.sql
│   ├── load_gold.sql
│   └── analytical_queries.sql
│
├── powerbi
│   └── dashboard_screenshots
│
├── docs
│   ├── architecture.png
│   └── data_flow.png
│
└── README.md
```

---

## Data Pipeline Flow

### Step 1: Data Ingestion

Azure Data Factory pipelines read source retail datasets and land them into the Bronze layer of Azure Data Lake Storage Gen2.

### Input Sources

- customers.csv
- products.csv
- stores.csv
- inventory.csv
- sales.csv

### Output

```text
adls/bronze/customers/
adls/bronze/products/
adls/bronze/stores/
adls/bronze/inventory/
adls/bronze/sales/
```

---

## Bronze Layer

The Bronze layer stores raw source data exactly as received.

### Activities

- Raw data ingestion
- Schema capture
- Audit column generation

### Audit Columns

```text
ingestion_timestamp
source_file_name
```

---

## Silver Layer

The Silver layer performs data cleansing and standardization.

### Transformations

- Duplicate removal
- Null value handling
- Data type casting
- Schema standardization
- Data quality validation

### Output Tables

```text
silver_customers
silver_products
silver_stores
silver_inventory
silver_sales
```

### Storage Format

```text
Delta Lake
```

---

## Gold Layer

The Gold layer contains business-ready datasets optimized for analytics.

### Fact Table

#### Fact_Sales

| Column |
|----------|
| Sales_ID |
| Customer_ID |
| Product_ID |
| Store_ID |
| Date_Key |
| Quantity |
| Sales_Amount |

---

### Dimension Tables

#### Dim_Customer

- Customer_ID
- Customer_Name
- Gender
- Region

#### Dim_Product

- Product_ID
- Product_Name
- Category
- Price

#### Dim_Store

- Store_ID
- Store_Name
- Location

#### Dim_Date

- Date_Key
- Day
- Month
- Quarter
- Year

---

## Apache Airflow Orchestration

Airflow manages the complete workflow.

### DAG Flow

```text
Start
  |
  v
ADF Ingestion
  |
  v
Bronze Processing
  |
  v
Silver Processing
  |
  v
Gold Processing
  |
  v
Snowflake Load
  |
  v
Validation Checks
  |
  v
End
```

### Features

- Scheduling
- Dependency Management
- Retry Logic
- Monitoring
- Alerting

---

## Snowflake Data Warehouse

### Database

```sql
CREATE DATABASE RETAIL_DB;
```

### Schema

```sql
CREATE SCHEMA ANALYTICS;
```

### Data Model

```text
FACT_SALES

DIM_CUSTOMER
DIM_PRODUCT
DIM_STORE
DIM_DATE
```

---

## Sample Business Queries

### Top Selling Products

```sql
SELECT
PRODUCT_NAME,
SUM(SALES_AMOUNT) AS TOTAL_SALES
FROM FACT_SALES FS
JOIN DIM_PRODUCT DP
ON FS.PRODUCT_ID = DP.PRODUCT_ID
GROUP BY PRODUCT_NAME
ORDER BY TOTAL_SALES DESC;
```

---

### Revenue by Store

```sql
SELECT
STORE_NAME,
SUM(SALES_AMOUNT) AS REVENUE
FROM FACT_SALES FS
JOIN DIM_STORE DS
ON FS.STORE_ID = DS.STORE_ID
GROUP BY STORE_NAME;
```

---

### Customer Purchase Analysis

```sql
SELECT
CUSTOMER_NAME,
SUM(SALES_AMOUNT) AS TOTAL_SPEND
FROM FACT_SALES FS
JOIN DIM_CUSTOMER DC
ON FS.CUSTOMER_ID = DC.CUSTOMER_ID
GROUP BY CUSTOMER_NAME;
```
## Power BI Dashboard

### Dashboard Components

- Total Revenue KPI
- Total Orders KPI
- Monthly Revenue Trend
- Top Products
- Customer Segmentation
- Sales by Store
- Inventory Trends

### Sample Insights

- Top Performing Stores
- Best Selling Products
- Customer Spending Patterns
- Regional Revenue Analysis

---

## Data Quality Checks

The project implements the following validations:

Duplicate Record Detection
Null Value Checks
Primary Key Validation
Schema Validation
Data Type Validation
Row Count Validation

---

## Key Features

End-to-End Data Engineering Pipeline
Medallion Architecture
Azure Cloud Services
Databricks PySpark Transformations
Apache Airflow Orchestration
Delta Lake Implementation
Snowflake Data Warehouse
Analytics-Ready Data Models
Power BI Reporting
Git Version Control

---

## Future Enhancements

- CI/CD using Azure DevOps
- GitHub Actions Integration
- Streaming Data using Kafka
- Automated Data Quality Monitoring
- Great Expectations Framework
- Data Observability Dashboard
- Infrastructure as Code using Terraform

---

## Learning Outcomes

Through this project I gained hands-on experience with:

- Azure Data Factory pipeline development
- Azure Data Lake Storage Gen2
- Azure Databricks and PySpark
- Delta Lake implementation
- Apache Airflow workflow orchestration
- Snowflake dimensional modeling
- SQL performance tuning
- Data quality management
- Power BI dashboard development
- Git and GitHub project management

---

