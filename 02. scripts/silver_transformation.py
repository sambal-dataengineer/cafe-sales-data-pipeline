import pandas as pd
from sqlalchemy import create_engine

# ==============================
# 1. DATABASE CONNECTION
# ==============================
username = 'postgres'
password = 'root'
host = 'localhost'
port = '5432'
database = 'cafe_sales_project'

engine = create_engine(f'postgresql://{username}:{password}@{host}:{port}/{database}')

# ==============================
# 2. READ FROM BRONZE
# ==============================
query = "SELECT * FROM bronze.raw_cafe_sales"
df = pd.read_sql(query, engine)

print("Raw Dataset Loaded:\n")
print(df.head(),"\n")

# ==============================
# 3. CLEANING STEPS
# ==============================

# Replace unknown and error
df = df.replace(r'(?i)unknown|error', pd.NA, regex=True)

# Clean Quantity
df['Quantity'] = df['Quantity'].astype(str).str.extract('(\d+)')
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')

# Clean Price Per Unit
df['Price Per Unit'] = df['Price Per Unit'].replace(r'[^\d.]', '', regex=True)
df['Price Per Unit'] = pd.to_numeric(df['Price Per Unit'], errors='coerce')

# Convert Date
df['Transaction Date'] = pd.to_datetime(df['Transaction Date'], errors='coerce')

# Standardize text
for col in ['Item', 'Payment Method', 'Location']:
    df[col] = df[col].astype(str).str.strip().str.lower()

# Handle missing values
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())
df['Price Per Unit'] = df['Price Per Unit'].fillna(df['Price Per Unit'].median())

df['Item'] = df['Item'].replace('nan', pd.NA)
df['Payment Method'] = df['Payment Method'].replace('nan', pd.NA)
df['Location'] = df['Location'].replace('nan', pd.NA)

df['Item'] = df['Item'].fillna(df['Item'].mode()[0])
df['Payment Method'] = df['Payment Method'].fillna(df['Payment Method'].mode()[0])
df['Location'] = df['Location'].fillna(df['Location'].mode()[0])

df['Transaction Date'] = df['Transaction Date'].ffill()

# Convert categories
df['Item'] = df['Item'].astype('category')
df['Payment Method'] = df['Payment Method'].astype('category')
df['Location'] = df['Location'].astype('category')

# Remove duplicates
df = df.drop_duplicates(subset=['Transaction ID'])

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

# ==============================
# 4. LOAD TO SILVER
# ==============================
df.to_sql(
    name = 'cleaned_cafe_sales',
    con = engine,
    schema = 'silver',
    if_exists = 'replace',
    index = False
)

print("Cleaned data loaded into silver.cleaned_cafe_sales")