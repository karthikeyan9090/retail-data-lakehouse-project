from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder \
    .appName("Gold Layer Transformation") \
    .getOrCreate()

# Read Silver Data
sales_df = spark.read.format("delta").load("/mnt/silver/sales")

customer_df = spark.read.format("delta").load("/mnt/silver/customers")

# Create Fact Sales Table
fact_sales_df = sales_df.select(
    "sale_id",
    "customer_id",
    "product_id",
    "store_id",
    "quantity",
    "sales_amount",
    "sale_date"
)

fact_sales_df.write \
    .format("delta") \
    .mode("overwrite") \
    .save("/mnt/gold/fact_sales")

# Create Customer Dimension
dim_customer_df = customer_df.select(
    "customer_id",
    "customer_name",
    "city"
)

dim_customer_df.write \
    .format("delta") \
    .mode("overwrite") \
    .save("/mnt/gold/dim_customer")

print("Gold layer transformation completed.")
