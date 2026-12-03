sales_df = spark.read.format("delta").load("/mnt/silver/sales")

sales_df.createOrReplaceTempView("sales")

gold_df = spark.sql("""
select *
from sales
""")

gold_df.write.format("delta").mode("overwrite").save("/mnt/gold/fact_sales")
