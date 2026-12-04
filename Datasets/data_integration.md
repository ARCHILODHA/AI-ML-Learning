
# Data Integration

## What is Data Integration?

Data integration is the process of combining data from multiple sources into a unified dataset.

It allows organizations to analyze information collected from different systems.

## Why is Data Integration Important?

- Combines information from different sources.
- Provides a unified view of data.
- Supports better decision-making.
- Improves analytical capabilities.
- Helps prepare data for machine learning.

## Common Data Sources

- CSV files.
- Excel files.
- SQL databases.
- APIs.
- Cloud storage.
- Enterprise applications.

## Data Integration Techniques

### 1. Data Consolidation

Combines data from multiple sources into a central repository.

### 2. Data Federation

Provides a unified view of data while the original data remains in separate systems.

### 3. Data Propagation

Transfers data between different systems.

### 4. Data Warehousing

Collects and stores data from multiple sources for reporting and analysis.

## Python Example

```python
import pandas as pd

customers = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Aman", "Riya", "Karan"]
})

orders = pd.DataFrame({
    "ID": [1, 2, 3],
    "Amount": [500, 800, 1200]
})

# Combine datasets using a common ID
merged = pd.merge(
    customers,
    orders,
    on="ID",
    how="inner"
)

print(merged)
