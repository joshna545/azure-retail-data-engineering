# Databricks notebook source
# 01 - Read source data from the ADLS Gen2 Bronze layer
#
# Configure storage access before running this notebook. Recommended options:
# - Unity Catalog external location / storage credential, or
# - Service principal / managed identity configured securely.
# Do not hardcode storage account keys, passwords, or client secrets.

storage_account = "<your-storage-account>"
container = "retail"
bronze_root = f"abfss://{container}@{storage_account}.dfs.core.windows.net/bronze"

transaction_path = f"{bronze_root}/transaction/"
product_path = f"{bronze_root}/product/"
store_path = f"{bronze_root}/store/"
# Update this path to the actual customer JSON-to-Parquet output folder created by ADF.
customer_path = f"{bronze_root}/customer/"

df_transactions = spark.read.format("parquet").load(transaction_path)
df_products = spark.read.format("parquet").load(product_path)
df_stores = spark.read.format("parquet").load(store_path)
df_customers = spark.read.format("parquet").load(customer_path)

display(df_transactions)
display(df_products)
display(df_stores)
display(df_customers)
