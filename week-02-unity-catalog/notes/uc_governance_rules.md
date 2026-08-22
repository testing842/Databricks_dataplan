# Unity Catalog Enterprise Governance Rules

Guidelines for implementing fine-grained access control and secure storage.

## 1. Row-Level Filtering & Column Masking
Unity Catalog supports SQL functions to dynamically restrict row or column values based on user group membership:

```sql
-- Create a row filter function
CREATE FUNCTION IF NOT EXISTS us_only_filter(country STRING)
RETURN IS_ACCOUNT_GROUP_MEMBER('US_Admins') OR country = 'US';

-- Bind the row filter to a table
ALTER TABLE sales_gold SET ROW FILTER us_only_filter ON (billing_country);
```

## 2. External Locations & Storage Credentials
* **Storage Credentials**: Map IAM Roles or Azure Managed Identities.
* **External Locations**: Map specific storage paths (e.g., `s3://prod-lakehouse/gold/`) to credentials.
* Always query metadata using `INFORMATION_SCHEMA` for security audits.
