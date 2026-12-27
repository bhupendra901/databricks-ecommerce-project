# Databricks notebook source
spark.sql("USE CATALOG workspace_catalog")
spark.sql("USE SCHEMA ecommerce")

# COMMAND ----------

customers_df = spark.table(
    "workspace_catalog.ecommerce.bronze_customers"
)

customers_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable(
        "workspace_catalog.ecommerce.customers_delta_practice"
    )

# COMMAND ----------

new_data = [
    (4, "Amit", "Pune")
]

new_df = spark.createDataFrame(
    new_data,
    ["customer_id", "customer_name", "city"]
)

display(new_df)

# COMMAND ----------

new_df.createOrReplaceTempView(
    "new_customers"
)

# COMMAND ----------

spark.sql("""
MERGE INTO workspace_catalog.ecommerce.customers_delta_practice t

USING new_customers s

ON t.customer_id = s.customer_id

WHEN MATCHED THEN
UPDATE SET *

WHEN NOT MATCHED THEN
INSERT *
""")

# COMMAND ----------

display(
    spark.sql("""
        SELECT *
        FROM workspace_catalog.ecommerce.customers_delta_practice
    """)
)

# COMMAND ----------

spark.sql("""
UPDATE workspace_catalog.ecommerce.customers_delta_practice

SET city = 'Hyderabad'

WHERE customer_id = 1
""")

# COMMAND ----------

display(
    spark.sql("""
        SELECT *
        FROM workspace_catalog.ecommerce.customers_delta_practice
        WHERE customer_id = 1
    """)
)

# COMMAND ----------

spark.sql("""
DELETE FROM workspace_catalog.ecommerce.customers_delta_practice

WHERE customer_id = 4
""")

# COMMAND ----------

display(
    spark.sql("""
        SELECT *
        FROM workspace_catalog.ecommerce.customers_delta_practice
    """)
)

# COMMAND ----------

display(
    spark.sql("""
        DESCRIBE HISTORY
        workspace_catalog.ecommerce.customers_delta_practice
    """)
)

# COMMAND ----------

display(
    spark.sql("""
        SELECT *
        FROM workspace_catalog.ecommerce.customers_delta_practice
        VERSION AS OF 1
    """)
)