# Databricks Asset Bundles (DABs) & Delta Live Tables (DLT)

Best practices for building and deploying production data pipeline bundles.

## 1. Databricks Asset Bundle (databricks.yml) Structure
```yaml
bundle:
  name: databricks_dataplan_pipeline

targets:
  dev:
    workspace:
      host: https://adb-dev.azuredatabricks.net
  prod:
    workspace:
      host: https://adb-prod.azuredatabricks.net

resources:
  pipelines:
    dlt_pipeline:
      name: production_dlt_pipeline
      target: gold_schema
      libraries:
        - notebook:
            path: ./dlt_pipeline_notebook.py
```

## 2. Delta Live Table Declaration
```python
import dlt
from pyspark.sql.functions import col

@dlt.table(comment="Raw payments transaction event logs")
def payments_raw():
    return spark.readStream.format("cloudFiles").option("cloudFiles.format", "json").load("/mnt/raw/payments")

@dlt.table(comment="Cleaned transactions table with constraint validation")
@dlt.expect_or_drop("valid_amount", "amount > 0")
def payments_cleaned():
    return dlt.read("payments_raw").filter(col("status") == "SUCCESS")
```
