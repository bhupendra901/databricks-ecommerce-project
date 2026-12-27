# Databricks notebook source
spark.sql("USE CATALOG workspace_catalog")
spark.sql("USE SCHEMA ecommerce")


# COMMAND ----------

customers = spark.table("workspace_catalog.ecommerce.bronze_customers")

products = spark.table("workspace_catalog.ecommerce.bronze_products")

orders = spark.table("workspace_catalog.ecommerce.bronze_orders")

# COMMAND ----------

display(customers)
display(products)
display(orders)

# COMMAND ----------

print( "customers columns: ",customers.columns)
print( "products columns: ",products.columns)
print( "orders columns: ",orders.columns)

# COMMAND ----------

customers = customers.dropDuplicates()

products = products.dropDuplicates()

orders = orders.dropDuplicates()

# COMMAND ----------

silver_df = customers.join(orders, "customer_id", "inner")
silver_df = silver_df.join(products, "product_id", "inner")

# COMMAND ----------

display(silver_df)

# COMMAND ----------

from pyspark.sql.functions import col
silver_df = silver_df.withColumn( "order_amount", col("price") * col("quantity") )

display(silver_df)

# COMMAND ----------

silver_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace_catalog.ecommerce.silver_orders")


# COMMAND ----------

display(
    spark.sql("""
        SELECT *
        FROM workspace_catalog.ecommerce.silver_orders
        LIMIT 10
    """)
)