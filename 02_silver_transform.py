# Databricks notebook source
# 02 - Clean, standardize, join and write the Silver layer

from pyspark.sql.functions import col

storage_account = "<your-storage-account>"
container = "retail"
lake_root = f"abfss://{container}@{storage_account}.dfs.core.windows.net"
bronze_root = f"{lake_root}/bronze"
silver_path = f"{lake_root}/silver/"

# Read Bronze data. Keep these paths aligned with the ADF sink folder structure.
df_transactions = spark.read.parquet(f"{bronze_root}/transaction/")
df_products = spark.read.parquet(f"{bronze_root}/product/")
df_stores = spark.read.parquet(f"{bronze_root}/store/")
df_customers = spark.read.parquet(f"{bronze_root}/customer/")

# Standardize data types.
df_transactions = df_transactions.select(
    col("transaction_id").cast("int"),
    col("customer_id").cast("int"),
    col("product_id").cast("int"),
    col("store_id").cast("int"),
    col("quantity").cast("int"),
    col("transaction_date").cast("date")
)

df_products = df_products.select(
    col("product_id").cast("int"),
    col("product_name"),
    col("category"),
    col("price").cast("double")
)

df_stores = df_stores.select(
    col("store_id").cast("int"),
    col("store_name"),
    col("location")
)

df_customers = (
    df_customers
    .select(
        col("customer_id").cast("int"),
        "first_name", "last_name", "email", "city",
        col("registration_date").cast("date")
    )
    .dropDuplicates(["customer_id"])
)

# Join transaction facts with customer, product and store attributes.
df_silver = (
    df_transactions
    .join(df_customers, "customer_id", "inner")
    .join(df_products, "product_id", "inner")
    .join(df_stores, "store_id", "inner")
    .withColumn("total_amount", col("quantity") * col("price"))
)

display(df_silver)

# Overwrite is used to mirror the supplied learning project.
# For production incremental loads, consider Delta MERGE and a reliable load strategy.
df_silver.write.format("delta").mode("overwrite").save(silver_path)

spark.sql(f"""
CREATE TABLE IF NOT EXISTS retail_silver_cleaned
USING DELTA
LOCATION '{silver_path}'
""")
