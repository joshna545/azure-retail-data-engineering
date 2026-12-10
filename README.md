Azure Retail Data Engineering project overview.
# Azure Retail Data Engineering Project

## Project Overview
An end-to-end retail data engineering project designed to integrate data from multiple sources, process large datasets and prepare business-ready data for sales analytics.

## Architecture
Data Sources → Azure Data Factory → Azure Data Lake Storage Gen2 → Azure Databricks → Delta Lake → Power BI

## Technologies Used
- Azure Data Factory (ADF)
- Azure Data Lake Storage Gen2 (ADLS Gen2)
- Azure Databricks
- PySpark
- Delta Lake
- Azure SQL Database
- REST API / JSON
- Power BI

## Data Sources
1. Transactions – Azure SQL Database
2. Products – Azure SQL Database
3. Stores – Azure SQL Database
4. Customers – JSON data

## Medallion Architecture

### 1. Bronze Layer
- Store raw source datasets.
- Use Parquet format.
- Maintain separate datasets for transactions, products, stores and customers.

### 2. Silver Layer
- Perform data type conversions.
- Remove duplicate customer records.
- Join transactions with customers, products and stores.
- Calculate total sales amount.

Formula:

`Total Amount = Quantity × Price`

- Store transformed data in Delta format.

### 3. Gold Layer
Aggregate sales data by:
- Transaction date
- Product
- Category
- Store
- Location

Business metrics:
- Total quantity sold
- Total sales amount
- Number of distinct transactions
- Average transaction value

## Databricks Implementation
The project includes three PySpark scripts:
- `01_read_bronze.py`
- `02_silver_transform.py`
- `03_gold_aggregate.py`

## Power BI Dashboard
The planned dashboard covers:
- Total sales
- Total quantity sold
- Total transactions
- Monthly sales trends
- Store-wise sales
- Product-wise sales
- Category-wise sales

See the `powerbi/` folder for dashboard assets.

## Repository Structure
- `adf/` – Azure Data Factory documentation
- `architecture/` – Project architecture
- `databricks/` – PySpark scripts
- `powerbi/` – Reporting assets
- `sample-data/` – Sample customer JSON
- `sql/` – SQL scripts

## Future Enhancements
- Incremental data loading
- Delta MERGE operations
- Pipeline monitoring
- Error handling
- CI/CD automation

## Project Purpose
Demonstrate practical Azure Data Engineering concepts, data integration, distributed processing and analytical data preparation.
