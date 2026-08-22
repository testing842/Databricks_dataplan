# PySpark Enterprise Broadcast Join Implementation

This script demonstrates optimizing large-to-small table joins using broadcast joins to avoid shuffling.

```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import broadcast, col

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("BroadcastJoinOptimization") \
    .getOrCreate()

# 1. Large transaction dataframe (e.g. 100M rows)
transactions_df = spark.read.format("delta").load("/mnt/gold/transactions")

# 2. Small lookup dataframe (e.g. 10K rows)
store_lookup_df = spark.read.format("delta").load("/mnt/gold/stores")

# Perform Broadcast Hash Join
optimized_join_df = transactions_df.join(
    broadcast(store_lookup_df),
    on="store_id",
    how="inner"
)

# Show execution plan to verify BroadcastHashJoin
optimized_join_df.explain(True)
```
