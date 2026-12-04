
# Parquet File Format

## What is Apache Parquet?

Apache Parquet is an open-source columnar storage file format designed for efficient storage and processing of structured data.

It is widely used in big data processing and analytics.

## Features

- Columnar storage.
- Efficient compression.
- Supports complex data types.
- Optimized analytical queries.
- Compatible with big data frameworks.

## Row-Based vs Columnar Storage

### Row-Based Storage

Stores complete records together.

Example:

| ID | Name | Age |
|---|---|---|
| 1 | Aman | 22 |
| 2 | Riya | 21 |

### Columnar Storage

Stores values from the same column together.

Example:

ID: 1, 2

Name: Aman, Riya

Age: 22, 21

Columnar storage is particularly useful when analytical queries access only selected columns.

## CSV vs Parquet

| Feature | CSV | Parquet |
|---|---|---|
| Storage | Text-based | Columnar binary |
| Compression | Not built in | Supported |
| Data Types | Limited | Rich type support |
| Analytics | Less optimized | Highly optimized |
| Human Readable | Yes | No |

## Python Example

Install required library:

```bash
pip install pandas pyarrow
