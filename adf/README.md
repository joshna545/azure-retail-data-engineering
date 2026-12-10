
# Azure Data Factory

## Project Overview
Azure Data Factory is intended to orchestrate the ingestion of retail data from multiple sources into Azure Data Lake Storage Gen2.

## Source Datasets
- Transactions
- Products
- Stores
- Customers JSON

## Pipeline Workflow
1. Connect to source datasets.
2. Configure Copy Data activities.
3. Ingest data into the Bronze layer.
4. Store files in Parquet format.

## Note
Pipeline export files were not included in this repository.
