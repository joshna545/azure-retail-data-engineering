
# Project Architecture

## Data Flow

Source Systems
      |
      v
Azure Data Factory
      |
      v
Azure Data Lake Storage Gen2
      |
      v
Azure Databricks - PySpark
      |
      v
Bronze → Silver → Gold
      |
      v
Power BI Analytics

## Architecture Components
- Azure SQL Database
- REST API / JSON
- Azure Data Factory
- ADLS Gen2
- Azure Databricks
- Delta Lake
- Power BI
