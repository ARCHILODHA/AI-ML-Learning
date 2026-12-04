# Data Deduplication

## What is Data Deduplication?

Data deduplication is the process of identifying and removing duplicate records from a dataset.

Duplicate records can increase storage requirements and negatively affect data analysis and machine learning results.

## Why is Deduplication Important?

- Improves data quality.
- Prevents repeated records.
- Reduces unnecessary storage.
- Improves analytical accuracy.
- Avoids biased model training caused by unintended duplication.

## Types of Duplicates

### 1. Exact Duplicates

Two or more records contain identical values.

### 2. Partial Duplicates

Records share some information but differ in other fields.

### 3. Near Duplicates

Records are almost identical but contain minor differences.

## Python Example

```python
import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Aman", "Karan"],
    "Age": [22, 21, 22, 24],
    "City": ["Delhi", "Jaipur", "Delhi", "Mumbai"]
}

df = pd.DataFrame(data)

# Count duplicate rows
print(df.duplicated().sum())

# Remove duplicate rows
df_cleaned = df.drop_duplicates()

print(df_cleaned)
