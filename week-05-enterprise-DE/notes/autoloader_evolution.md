# Databricks Auto Loader (cloudFiles) Ingestion & Schema Evolution

Guide for using Auto Loader to ingest high-volume incremental files into Delta tables.

## 1. Trigger Mode Comparison
* **Directory Listing**: Lists folders recursively. Ideal for < 1 million files.
* **File Notification**: Uses AWS SQS/SNS or Azure Event Grid. Required for high-throughput tables.

```python
# Streaming ingest with Auto Loader
df = spark.readStream \
    .format("cloudFiles") \
    .option("cloudFiles.format", "json") \
    .option("cloudFiles.schemaLocation", "/mnt/telemetry/_schemas") \
    .option("cloudFiles.schemaEvolutionMode", "addNewColumns") \
    .load("/mnt/telemetry/raw_events")

df.writeStream \
    .format("delta") \
    .option("checkpointLocation", "/mnt/telemetry/_checkpoints") \
    .start("/mnt/gold/telemetry_delta")
```
