# Databricks notebook source
spark.sql("USE CATALOG workspace_catalog")
spark.sql("USE SCHEMA ecommerce")


# COMMAND ----------

silver_df = spark.table(
    "workspace_catalog.ecommerce.silver_orders"
)

display(silver_df)

# COMMAND ----------

from pyspark.sql.functions import sum

customer_sales = (
    silver_df
    .groupBy("customer_name")
    .agg(sum("order_amount").alias("revenue"))
)

display(customer_sales)

# COMMAND ----------

from pyspark.sql.window import Window
from pyspark.sql.functions import dense_rank, col

window_spec = Window.orderBy(
    col("revenue").desc()
)

rank_df = customer_sales.withColumn(
    "rank",
    dense_rank().over(window_spec)
)

display(rank_df)

# COMMAND ----------

top_customers = rank_df.filter(
    col("rank") == 1
)

display(top_customers)

# COMMAND ----------

