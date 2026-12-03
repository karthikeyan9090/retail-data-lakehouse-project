from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Bronze Load").getOrCreate()

df = spark.read.csv("/mnt/raw/sales.csv", header=True)

df.write.mode("overwrite").parquet("/mnt/bronze/sales")
