# Databricks notebook source
# 03 - Aggregate Silver data into the Gold sales summary

from pyspark.sql.functions import sum as _sum, countDistinct, avg

storage_account = "<your-storage-account>"
container = "retail"
lake_root = f"abfss://{container}@{storage_account}.dfs.core.windows.net"
silver_path = f"{lake_root}/silver/"
gold_path = f"{lake_root}/gold/"

silver_df = spark.read.format("delta").load(silver_path)

gold_df = (
    silver_df
    .groupBy(
        "transaction_date",
        "product_id", "product_name", "category",
        "store_id", "store_name", "location"
    )
    .agg(
        _sum("quantity").alias("total_quantity_sold"),
        _sum("total_amount").alias("total_sales_amount"),
        countDistinct("transaction_id").alias("number_of_transactions"),
        avg("total_amount").alias("average_transaction_value")
    )
)

display(gold_df)

gold_df.write.format("delta").mode("overwrite").save(gold_path)

spark.sql(f"""
CREATE TABLE IF NOT EXISTS retail_gold_sales_summary
USING DELTA
LOCATION '{gold_path}'
""")

# Example validation query:
# SELECT * FROM retail_gold_sales_summary;
