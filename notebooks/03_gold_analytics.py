# Databricks notebook source
spark.sql("USE CATALOG workspace_catalog")
spark.sql("USE SCHEMA ecommerce")

# COMMAND ----------

silver_df = spark.table("workspace_catalog.ecommerce.silver_orders")
display(silver_df) 

# COMMAND ----------

silver_df.columns

# COMMAND ----------

from pyspark.sql.functions import sum

city_sales = (
    silver_df
    .groupBy("city")
    .agg(sum("order_amount").alias("total_sales"))
)

display(city_sales)

# COMMAND ----------

city_sales.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable(
        "workspace_catalog.ecommerce.gold_city_sales"
    )

# COMMAND ----------

product_sales = (
    silver_df
    .groupBy("product_name")
    .agg(sum("order_amount").alias("revenue"))
)

display(product_sales)

# COMMAND ----------

product_sales.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable(
        "workspace_catalog.ecommerce.gold_product_sales"
    )

# COMMAND ----------

display(
    spark.sql("""
        SHOW TABLES IN workspace_catalog.ecommerce
    """)
)

# COMMAND ----------

display(
    spark.sql("""
        SELECT *
        FROM workspace_catalog.ecommerce.gold_city_sales
        ORDER BY total_sales DESC
    """)
)

# COMMAND ----------

display(
    spark.sql("""
        SELECT *
        FROM workspace_catalog.ecommerce.gold_product_sales
        ORDER BY revenue DESC
    """)
)

# COMMAND ----------

from pyspark.sql.functions import sum

silver_total = silver_df.agg(
    sum("order_amount").alias("total")
).collect()[0]["total"]

city_total = city_sales.agg(
    sum("total_sales").alias("total")
).collect()[0]["total"]

product_total = product_sales.agg(
    sum("revenue").alias("total")
).collect()[0]["total"]

print("Silver Revenue:", silver_total)
print("City Revenue:", city_total)
print("Product Revenue:", product_total)