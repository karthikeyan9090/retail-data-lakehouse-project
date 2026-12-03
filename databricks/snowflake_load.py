from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

snowflake_options = {
    "sfURL": "sampleaccount.snowflakecomputing.com",
    "sfUser": "user",
    "sfPassword": "password",
    "sfDatabase": "RETAIL_DB",
    "sfSchema": "ANALYTICS",
    "sfWarehouse": "COMPUTE_WH"
}

fact_df = spark.read.format("delta").load("/mnt/gold/fact_sales")

fact_df.write \
    .format("snowflake") \
    .options(**snowflake_options) \
    .option("dbtable", "FACT_SALES") \
    .mode("overwrite") \
    .save()

print("Snowflake load completed.")
