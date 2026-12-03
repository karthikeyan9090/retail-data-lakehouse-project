from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Silver Layer Processing") \
    .getOrCreate()

# Read Bronze Sales Data
sales_df = spark.read.parquet("/mnt/bronze/sales")

# Basic Cleaning
sales_clean_df = sales_df.dropDuplicates()

sales_clean_df = sales_clean_df.filter(
    col("sales_amount").isNotNull()
)

sales_clean_df.write \
    .format("delta") \
    .mode("overwrite") \
    .save("/mnt/silver/sales")

# Read Bronze Customer Data
customer_df = spark.read.parquet("/mnt/bronze/customers")

customer_clean_df = customer_df.dropDuplicates()

customer_clean_df.write \
    .format("delta") \
    .mode("overwrite") \
    .save("/mnt/silver/customers")

print("Silver layer processing completed.")
