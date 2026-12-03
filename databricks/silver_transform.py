df = spark.read.parquet("/mnt/bronze/sales")

clean_df = df.dropDuplicates()

clean_df.write.format("delta").mode("overwrite").save("/mnt/silver/sales")
