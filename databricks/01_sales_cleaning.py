# Databricks notebook source
# MAGIC %sql
# MAGIC SHOW VOLUMES IN workspace.default

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES IN workspace.default

# COMMAND ----------

display(dbutils.fs.ls("/Volumes/workspace/default/raw_sales/"))

# COMMAND ----------

raw_path = "/Volumes/workspace/default/raw_sales/"

raw = (spark.read
       .option("header", True)       # first line = column names
       .option("inferSchema", True)  # guess the column types
       .csv(raw_path))               # read EVERY csv in the folder

print("Rows:", raw.count())
raw.printSchema()
display(raw.limit(10))

from pyspark.sql import functions as F

# 1. Remove duplicate rows
deduped = raw.dropDuplicates()
print("Duplicates removed:", raw.count() - deduped.count())

# 2. Keep bad quantities aside, continue with the good ones
rejected = deduped.filter(F.col("quantity") <= 0)
good     = deduped.filter(F.col("quantity") > 0)
print("Rejected rows:", rejected.count())

# 3. Fill missing regions, add the total
clean = (good
         .fillna({"region": "Unknown"})
         .withColumn("total_amount", F.round(F.col("quantity") * F.col("unit_price"), 2)))
print("Clean rows:", clean.count())

display(clean.orderBy("order_id").limit(10))

# COMMAND ----------

clean.write.mode("overwrite").saveAsTable("workspace.default.sales_clean")
rejected.write.mode("overwrite").saveAsTable("workspace.default.sales_rejected")
print("Saved.")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT region,
# MAGIC        COUNT(*)                    AS orders,
# MAGIC        ROUND(SUM(total_amount), 2) AS revenue
# MAGIC FROM workspace.default.sales_clean
# MAGIC GROUP BY region
# MAGIC ORDER BY revenue DESC

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.reporting

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.reporting.regions AS
# MAGIC SELECT * FROM VALUES
# MAGIC     ('North', 'Priya'), ('South', 'Arjun'),
# MAGIC     ('East',  'Neha'),  ('West',  'Vikram')
# MAGIC AS t(region, manager)

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.reporting.sales_by_month AS
# MAGIC SELECT date_format(order_date, 'yyyy-MM') AS month,
# MAGIC        COUNT(*)                           AS orders,
# MAGIC        ROUND(SUM(total_amount), 2)        AS revenue
# MAGIC FROM workspace.default.sales_clean
# MAGIC GROUP BY 1
# MAGIC ORDER BY 1

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.reporting.sales_by_region AS
# MAGIC SELECT s.region,
# MAGIC        r.manager,
# MAGIC        COUNT(*)                      AS orders,
# MAGIC        ROUND(SUM(s.total_amount), 2) AS revenue
# MAGIC FROM workspace.default.sales_clean s
# MAGIC LEFT JOIN workspace.reporting.regions r ON s.region = r.region
# MAGIC GROUP BY s.region, r.manager
# MAGIC ORDER BY revenue DESC

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from sales_clean

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES IN workspace.reporting

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.reporting.top_products AS
# MAGIC SELECT product, SUM(quantity) AS units, ROUND(SUM(total_amount), 2) AS revenue
# MAGIC FROM workspace.default.sales_clean
# MAGIC GROUP BY product
# MAGIC ORDER BY revenue DESC
# MAGIC LIMIT 5

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.reporting.top_reps AS
# MAGIC SELECT sales_rep, COUNT(*) AS orders, ROUND(SUM(total_amount), 2) AS revenue
# MAGIC FROM workspace.default.sales_clean
# MAGIC GROUP BY sales_rep
# MAGIC ORDER BY revenue DESC
# MAGIC LIMIT 5

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES IN workspace.reporting

# COMMAND ----------



# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM workspace.default.sales_clean VERSION AS OF 0