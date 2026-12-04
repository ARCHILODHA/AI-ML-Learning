
# Data Sampling

## What is Data Sampling?

Data sampling is the process of selecting a smaller representative subset from a larger dataset.

It is used when working with large datasets where analyzing every record may be expensive or unnecessary.

## Why is Sampling Important?

- Reduces computational cost.
- Saves processing time.
- Makes exploratory analysis easier.
- Helps create manageable datasets.
- Supports statistical analysis.

## Types of Sampling

### 1. Simple Random Sampling

Every record has an equal chance of being selected.

### 2. Stratified Sampling

The population is divided into groups called strata, and samples are selected from each group.

### 3. Systematic Sampling

Selects records at regular intervals.

### 4. Cluster Sampling

Divides the population into clusters and selects entire clusters for analysis.

## Python Example

```python
import pandas as pd

df = pd.read_csv("dataset.csv")

# Simple random sampling
sample = df.sample(n=100, random_state=42)

print(sample)
