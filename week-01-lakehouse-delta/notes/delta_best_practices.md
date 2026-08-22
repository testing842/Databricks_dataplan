# Enterprise Delta Lake Optimization Guide

Best practices for managing and optimizing large-scale Delta tables in Databricks.

## 1. Z-Ordering vs. Liquid Clustering

| Feature | Z-Ordering | Liquid Clustering |
| :--- | :--- | :--- |
| **Mechanics** | Static multi-dimensional clustering | Dynamic, incremental clustering |
| **Partitioning** | Requires partition column layout | Replaces traditional partitioning |
| **Write Cost** | High rewrite overhead | Low overhead, incremental layout |
| **Use Case** | Read-heavy queries with fixed filters | High-ingest tables with varied queries |

### Best Practices:
* Run `OPTIMIZE table_name ZORDER BY (col1, col2)` weekly.
* Transition high-frequency ingest tables to Liquid Clustering in Databricks Runtime 13.3+.
* Run `VACUUM table_name RETAIN 168 HOURS` to clean up expired data files.
