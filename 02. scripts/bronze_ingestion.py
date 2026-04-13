import pandas as pd
from sqlalchemy import create_engine

# ==============================
# 1. DATABASE CONNECTION
# ==============================
username = "postgres"
password = "root"
host = "localhost"
port = "5432"
database = "cafe_sales_project"

engine = create_engine(f'postgresql://{username}:{password}@{host}:{port}/{database}')

# ==============================
# 2. READ RAW CSV (NO CLEANING)
# ==============================
file_path = r"C:\Users\samba\OneDrive\Desktop\Data Cleaning/dirty_cafe_sales.csv"

df = pd.read_csv(file_path)

print(df.head())
print(df.tail())
print(df.sample(10))

# ==============================
# 3. PUSH TO POSTGRESQL (BRONZE)
# ==============================
df.to_sql(
    name = "raw_cafe_sales",
    con = engine,
    schema = "bronze",
    if_exists = "replace",                  # overwrite if exists
    index = False
)

print("Data successfully loaded into bronze.raw_cafe_sales")