# Run this script in Jupyter Notebook. It is already present with the name 'Data Cleaning of Cafe Sales'

import pandas as pd

df = pd.read_csv('dirty_cafe_sales.csv')
df.head(10)
df.tail(10)
df.shape
df.columns
df.info()
df.describe(include = 'all')

missing_count = df.isnull().sum()
missing_percent = (missing_count / len(df)) * 100

pd.DataFrame({
    'Missing Count': missing_count,
    'Missing %' : missing_percent
})

df.duplicated().sum()

df['Item'].unique()
df['Quantity'].unique()
df['Price Per Unit'].unique()
df['Payment Method'].unique()

df['Item'].value_counts().head(10)
df['Quantity'].value_counts().head(10)
df['Price Per Unit'].value_counts().head(10)
df['Payment Method'].value_counts().head(10)

# Replace unknown and error
df.replace(['unknown', 'error'], pd.NA, inplace = True)

# Clean Quantity
df['Quantity'] = df['Quantity'].str.extract('(\d+)')
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')

# Clean Price Per Unit
df['Price Per Unit'] = df['Price Per Unit'].replace(r'[^\d.]', '', regex=True)
df['Price Per Unit'] = pd.to_numeric(df['Price Per Unit'], errors='coerce')

# Convert Date
df['Transaction Date'] = pd.to_datetime(df['Transaction Date'], errors='coerce')

# Standardize text
for col in ['Item', 'Payment Method', 'Location']:
    df[col] = df[col].astype(str).str.strip().str.lower()

# Convert categories
df['Item'] = df['Item'].astype('category')
df['Payment Method'] = df['Payment Method'].astype('category')
df['Location'] = df['Location'].astype('category')

df.dtypes

# Handle missing values
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())
df['Price Per Unit'] = df['Price Per Unit'].fillna(df['Price Per Unit'].median())
df['Item'] = df['Item'].fillna(df['Item'].mode()[0])
df['Payment Method'] = df['Payment Method'].fillna(df['Payment Method'].mode()[0])
df['Location'] = df['Location'].fillna(df['Location'].mode()[0])
df['Transaction Date'] = df['Transaction Date'].ffill()

# Remove duplicates
df = df.drop_duplicates()

# Remove invalid values
df = df[(df['Quantity'] > 0) & (df['Price Per Unit'] > 0)]

# Feature Engineering
df['Total Spent'] = df['Quantity'] * df['Price Per Unit']

# Remove outliers
for col in ['Quantity', 'Price Per Unit', 'Total Spent']:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    df = df[(df[col] >= Q1 - 1.5 * IQR) & 
            (df[col] <= Q3 + 1.5 * IQR)]

# Final Check
df
df.info()
df.describe(include = 'all')
df.dtypes
df['Item'].unique()
df['Location'].unique()
df['Payment Method'].unique()
df.isnull().sum()
df.duplicated().sum()

# Export
df.to_csv('cleaned_dataset.csv', index=False)