# Data Schema Validation

## What is Data Schema Validation?

Data schema validation is the process of checking whether a dataset follows a predefined structure and set of rules.

A schema defines the expected columns, data types, and constraints of a dataset.

## Why is Schema Validation Important?

- Ensures consistent data structure.
- Detects missing columns.
- Prevents incorrect data types.
- Identifies invalid values.
- Improves data pipeline reliability.

## Common Validation Rules

| Rule | Description |
|---|---|
| Required Fields | Important columns must exist |
| Data Types | Values must have expected types |
| Null Checks | Required fields cannot be empty |
| Range Checks | Values must follow defined limits |
| Uniqueness | Selected fields must contain unique values |

## Python Example Using Pandas

```python
import pandas as pd

df = pd.DataFrame({
    "Name": ["Aman", "Riya", "Karan"],
    "Age": [22, 21, 24],
    "Email": [
        "aman@example.com",
        "riya@example.com",
        "karan@example.com"
    ]
})

required_columns = ["Name", "Age", "Email"]

# Check required columns
for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")

# Validate age
if not pd.api.types.is_numeric_dtype(df["Age"]):
    raise TypeError("Age must be numeric")

# Check missing values
if df[required_columns].isnull().any().any():
    raise ValueError("Missing values detected")

print("Schema validation successful!")
