from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp, input_file_name

spark = SparkSession.builder \
    .appName("Bronze Layer Load") \
    .getOrCreate()

# Sales Data
sales_df = spark.read \
    .option("header", "true") \
    .csv("/mnt/raw/sales.csv")

sales_df = sales_df \
    .withColumn("ingestion_timestamp", current_timestamp()) \
    .withColumn("source_file", input_file_name())

sales_df.write \
    .mode("overwrite") \
    .parquet("/mnt/bronze/sales")

# Customer Data
customer_df = spark.read \
    .option("header", "true") \
    .csv("/mnt/raw/customers.csv")

customer_df.write \
    .mode("overwrite") \
    .parquet("/mnt/bronze/customers")

print("Bronze layer load completed successfully.")
