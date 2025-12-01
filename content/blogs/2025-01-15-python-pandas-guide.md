---
title: "Mastering Pandas: A Complete Guide for Data Wrangling"
date: "2025-01-15"
author: "Mansoor Sarookh"
categories: ["Python", "Data Science"]
tags: ["pandas", "dataframes", "data-wrangling", "tutorial"]
summary: "Learn the essential Pandas operations for loading, cleaning, transforming, and analyzing data. A comprehensive guide with practical examples."
thumbnail: "static/images/blog_pandas.jpg"
---

# Mastering Pandas: A Complete Guide for Data Wrangling 📊

**Pandas** is the cornerstone of data science in Python. Whether you're cleaning messy datasets, performing statistical analysis, or preparing data for machine learning, Pandas is indispensable.

In this guide, I'll cover the essential Pandas operations with practical examples you can use immediately.

## Table of Contents

1. [Getting Started](#getting-started)
2. [Loading Data](#loading-data)
3. [Data Exploration](#data-exploration)
4. [Data Cleaning](#data-cleaning)
5. [Data Transformation](#data-transformation)
6. [Grouping & Aggregation](#grouping--aggregation)
7. [Merging DataFrames](#merging-dataframes)
8. [Tips & Best Practices](#tips--best-practices)

## Getting Started

### Installation

```bash
pip install pandas numpy matplotlib seaborn
```

### Import Statements

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 100)
```

## Loading Data

### From CSV

```python
# Basic load
df = pd.read_csv('data.csv')

# With specific parameters
df = pd.read_csv(
    'data.csv',
    sep=',',           # Delimiter
    header=0,          # Row number for column names
    dtype={'age': int, 'name': str},  # Specify column types
    na_values=['NA', 'N/A', '?'],     # Define missing values
)
```

### From Excel, JSON, SQL

```python
# From Excel
df = pd.read_excel('data.xlsx', sheet_name=0)

# From JSON
df = pd.read_json('data.json')

# From SQL (requires SQLAlchemy)
from sqlalchemy import create_engine
engine = create_engine('sqlite:///database.db')
df = pd.read_sql('SELECT * FROM table_name', engine)
```

## Data Exploration

### Basic Information

```python
# Shape and info
print(df.shape)              # (rows, columns)
print(df.info())             # Data types, missing values
print(df.describe())         # Statistical summary
print(df.head())             # First 5 rows
print(df.tail())             # Last 5 rows

# Column names and types
print(df.columns)
print(df.dtypes)

# Check for missing values
print(df.isnull().sum())
print(df.isnull().sum() / len(df) * 100)  # Percentage missing
```

### Data Indexing

```python
# Column access
df['column_name']
df[['col1', 'col2']]

# Row access
df.iloc[0]           # First row by position
df.loc['index_name'] # Row by index label
df[df['age'] > 30]   # Conditional filtering

# Boolean indexing
df[(df['age'] > 25) & (df['salary'] > 50000)]
```

## Data Cleaning

### Handling Missing Values

```python
# Check missing values
missing = df.isnull().sum()

# Drop rows with any missing values
df_clean = df.dropna()

# Drop rows where specific column is missing
df_clean = df.dropna(subset=['age'])

# Fill missing values
df['age'].fillna(df['age'].mean(), inplace=True)  # Mean imputation
df['name'].fillna('Unknown', inplace=True)        # Fill with constant
df.fillna(method='ffill', inplace=True)           # Forward fill
df.fillna(method='bfill', inplace=True)           # Backward fill
```

### Removing Duplicates

```python
# Find duplicates
df.duplicated()

# Remove duplicates
df_clean = df.drop_duplicates()
df_clean = df.drop_duplicates(subset=['name', 'email'])

# Count duplicates
print(df.duplicated().sum())
```

### Data Type Conversion

```python
# Convert data types
df['age'] = df['age'].astype(int)
df['salary'] = df['salary'].astype(float)
df['date'] = pd.to_datetime(df['date'])

# Check conversion
print(df.dtypes)
```

## Data Transformation

### String Operations

```python
# String methods
df['name'] = df['name'].str.upper()
df['name'] = df['name'].str.lower()
df['name'] = df['name'].str.strip()

# String contains/replace
df[df['name'].str.contains('John')]
df['name'] = df['name'].str.replace('John', 'Jon')

# Split strings
df[['first', 'last']] = df['name'].str.split(' ', expand=True)
```

### Creating New Columns

```python
# Based on existing columns
df['full_name'] = df['first_name'] + ' ' + df['last_name']
df['is_adult'] = df['age'] >= 18

# Using apply with custom function
def categorize_age(age):
    if age < 18:
        return 'Minor'
    elif age < 65:
        return 'Adult'
    else:
        return 'Senior'

df['age_category'] = df['age'].apply(categorize_age)

# Using lambda
df['salary_per_year'] = df['salary_per_month'].apply(lambda x: x * 12)
```

## Grouping & Aggregation

### GroupBy Operations

```python
# Group by single column
by_department = df.groupby('department')

# Aggregation
by_department['salary'].mean()
by_department['salary'].sum()
by_department.size()  # Count

# Multiple aggregations
agg_result = df.groupby('department').agg({
    'salary': ['mean', 'sum', 'std'],
    'age': 'mean',
    'name': 'count'
})

# Custom aggregation
df.groupby('department')['salary'].agg([
    ('avg_salary', 'mean'),
    ('total_salary', 'sum'),
    ('employee_count', 'size')
])
```

### Pivot Tables

```python
# Create pivot table
pivot = pd.pivot_table(
    df,
    values='salary',
    index='department',
    columns='gender',
    aggfunc='mean'
)

print(pivot)
```

## Merging DataFrames

```python
# Concatenate (stack) DataFrames
df_combined = pd.concat([df1, df2], axis=0)  # Vertically
df_combined = pd.concat([df1, df2], axis=1)  # Horizontally

# Merge (join) on common column
df_merged = pd.merge(
    df1,
    df2,
    on='id',           # Common column
    how='inner'        # 'inner', 'left', 'right', 'outer'
)

# Merge on different column names
df_merged = pd.merge(
    df1,
    df2,
    left_on='employee_id',
    right_on='emp_id',
    how='left'
)
```

## Tips & Best Practices

### Performance Optimization

```python
# Use vectorized operations (faster than loops)
df['new_col'] = df['col1'] + df['col2']  # ✅ Good

# Avoid this (slow)
# for i in range(len(df)):
#     df.loc[i, 'new_col'] = df.loc[i, 'col1'] + df.loc[i, 'col2']

# Use query() for filtering (often faster)
df.query('age > 30 and salary > 50000')

# Use categorical data for large datasets
df['category'] = df['category'].astype('category')
```

### Memory Efficiency

```python
# Use appropriate data types
df['age'] = df['age'].astype('int8')      # Instead of int64
df['is_active'] = df['is_active'].astype('bool')

# Drop unused columns
df = df.drop(['unnecessary_col1', 'unnecessary_col2'], axis=1)

# Read only needed columns
df = pd.read_csv('large_file.csv', usecols=['col1', 'col2'])
```

### Code Style

```python
# Use method chaining (more readable)
df_clean = (df
    .dropna()
    .drop_duplicates()
    .query('age > 18')
    .sort_values('age')
)
```

## Real-World Example

Here's a complete example combining these concepts:

```python
import pandas as pd

# Load data
df = pd.read_csv('employees.csv')

# Explore
print(df.info())
print(df.describe())

# Clean
df = df.dropna(subset=['salary'])
df['hire_date'] = pd.to_datetime(df['hire_date'])

# Transform
df['experience_years'] = (pd.Timestamp.now() - df['hire_date']).dt.days / 365.25
df['salary_level'] = pd.cut(df['salary'], bins=3, labels=['Low', 'Mid', 'High'])

# Analyze
summary = df.groupby('department').agg({
    'salary': ['mean', 'sum'],
    'experience_years': 'mean',
    'name': 'count'
}).round(2)

print(summary)
```

## Conclusion

Pandas is incredibly powerful! These fundamentals will handle 80% of your data wrangling tasks. Keep practicing with real datasets, and you'll master data manipulation in no time.

### Next Steps

- 📚 [Official Pandas Documentation](https://pandas.pydata.org/)
- 🎓 [10 Minutes to Pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- 🧑‍💻 Practice with [Kaggle Datasets](https://www.kaggle.com/)

---

**Happy data wrangling! 🎯**

*Have questions or tips? Drop a comment on GitHub or reach out via LinkedIn!*