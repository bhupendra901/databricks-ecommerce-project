# Databricks notebook source
spark.sql("USE CATALOG workspace_catalog")
spark.sql("USE SCHEMA ecommerce")

# COMMAND ----------

# Customers

customers_df = spark.read.csv(
    "/Volumes/workspace_catalog/ecommerce/raw/customers.txt",
    header=True,
    inferSchema=True
)

customers_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("ecommerce.bronze_customers")

# COMMAND ----------

# Products

products_df = spark.read.csv(
    "/Volumes/workspace_catalog/ecommerce/raw/products.txt",
    header=True,
    inferSchema=True
)

products_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("ecommerce.bronze_products")

# COMMAND ----------

# Orders

orders_df = spark.read.csv(
    "/Volumes/workspace_catalog/ecommerce/raw/orders.txt",
    header=True,
    inferSchema=True
)

orders_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("ecommerce.bronze_orders")

# COMMAND ----------

