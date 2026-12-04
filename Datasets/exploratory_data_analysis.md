# Exploratory Data Analysis (EDA)

## What is Exploratory Data Analysis?

Exploratory Data Analysis (EDA) is the process of analyzing and understanding a dataset before applying machine learning algorithms.

It helps identify patterns, relationships, distributions, and unusual observations in data.

## Why is EDA Important?

- Understand dataset structure.
- Identify missing values.
- Detect unusual patterns.
- Understand relationships between variables.
- Identify potential data quality issues.
- Select relevant features for machine learning.

## Types of EDA

### 1. Univariate Analysis

Analyzes one variable at a time.

Examples:
- Mean
- Median
- Mode
- Histogram
- Frequency distribution

### 2. Bivariate Analysis

Analyzes relationships between two variables.

Examples:
- Correlation
- Scatter plots
- Cross-tabulation

### 3. Multivariate Analysis

Analyzes relationships between three or more variables.

Examples:
- Pair plots
- Correlation matrices
- Principal Component Analysis

## Python Example

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

# Display first five rows
print(df.head())

# Dataset information
print(df.info())

# Statistical summary
print(df.describe())

# Check missing values
print(df.isnull().sum())

# Visualize numerical data
df.hist(figsize=(10, 8))
plt.tight_layout()
plt.show()
