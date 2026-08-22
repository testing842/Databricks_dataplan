# Spark Performance: Adaptive Query Execution (AQE)

Configuring AQE to resolve performance issues like memory spill and bad partition sizes.

## Core AQE Configurations
AQE is enabled by default in Databricks Runtime 7.3+, but can be configured for advanced workflows:

```python
# Enable AQE
spark.conf.set("spark.sql.adaptive.enabled", "true")

# Dynamically coalesce partitions after shuffle to prevent small-file overhead
spark.conf.set("spark.sql.adaptive.coalescePartitions.enabled", "true")
spark.conf.set("spark.sql.adaptive.advisoryPartitionSizeInBytes", "134217728") # 128MB target

# Optimize skew joins automatically
spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "true")
spark.conf.set("spark.sql.adaptive.skewJoin.skewedPartitionFactor", "5")
```

## Mitigating Disk Spill
* Increase `spark.executor.memory`.
* Adjust partition count to reduce data per task (`spark.sql.shuffle.partitions`).
