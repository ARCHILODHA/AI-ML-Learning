
# Data Collection

## What is Data Collection?

Data collection is the process of gathering information from different sources for analysis, research, and machine learning applications.

The quality and quantity of collected data directly influence the performance of machine learning models.

## Sources of Data

### 1. Structured Data

Data organized in rows and columns.

Examples:
- CSV files
- Excel spreadsheets
- SQL databases

### 2. Unstructured Data

Data without a predefined tabular structure.

Examples:
- Images
- Videos
- Audio recordings
- Documents

### 3. Semi-Structured Data

Data that contains organizational elements but does not follow a strict tabular structure.

Examples:
- JSON
- XML
- Log files

## Data Collection Methods

- Surveys and questionnaires.
- Web scraping.
- APIs.
- Database queries.
- Sensors and IoT devices.
- Public datasets.
- Manual data entry.

## Python Example

Collect data from a CSV file:

```python
import pandas as pd

data = pd.read_csv("dataset.csv")

print(data.head())
print(data.shape)
