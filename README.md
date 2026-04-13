# ☕ Cafe Sales Data Pipeline

> An end-to-end data engineering project — from raw CSV to a multi-layer PostgreSQL pipeline, Power BI dashboard, and machine learning revenue forecasting.

---

## 🏅 Badges

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?logo=postgresql)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Project Overview

This project builds a complete data engineering pipeline for a fictional café business. Starting from a single dirty CSV file, the data is ingested, cleaned, transformed, and loaded into a multi-layer PostgreSQL warehouse (Bronze → Silver → Gold). A 4-page Power BI dashboard provides business intelligence insights, while a machine learning layer forecasts future daily revenue using three regression models.

The project demonstrates real-world data engineering skills including data ingestion, data quality handling, dimensional modelling, business intelligence reporting, and predictive analytics — all within a single end-to-end pipeline.

---

## 🏗️ Pipeline Architecture

````text
Raw CSV Files
     │
     ▼
Bronze Layer
(raw ingestion into PostgreSQL)
     │
     ▼
Silver Layer
(cleaning and transformation using pandas)
     │
     ▼
Gold Layer
(analytics-ready + ML-ready tables in PostgreSQL)
     │
     ├──────────────► Power BI Dashboard
     │
     └──────────────► Machine Learning Models
                             │
                             ▼
                    Future Revenue Predictions

---

## 🛠️ Tech Stack

| Category         | Tools / Libraries                                      |
|------------------|--------------------------------------------------------|
| Language         | Python 3.10+                                          |
| Data Processing  | pandas, numpy                                         |
| Machine Learning | scikit-learn, xgboost, joblib                         |
| Database ORM     | SQLAlchemy, psycopg2                                  |
| Visualisation    | matplotlib, seaborn                                   |
| Database         | PostgreSQL 15 (pgAdmin)                               |
| BI Dashboard     | Power BI Desktop                                      |
| Notebook         | Jupyter Notebook / VS Code                            |
| Version Control  | Git + GitHub                                          |

---

## 📁 Project Structure

cafe_sales_pipeline/
│
├── data/
│   ├── dirty_cafe_sales.csv          # Original raw dataset
│   └── cleaned_cafe_sales.csv        # Cleaned version (post-Silver layer)
│
├── scripts/
│   ├── bronze_ingestion.py           # Loads raw CSV → PostgreSQL Bronze
│   ├── dirty_cafe_sales_data_cleaning.py  # Standalone cleaning script
│   └── silver_transformation.py     # Cleans bronze → Silver layer
│
├── sql/
│   ├── bronze/                       # SQL for Bronze layer setup
│   ├── silver/                       # SQL for Silver layer setup
│   └── gold/                         # SQL for all 7 Gold layer tables
│
├── dashboard/
│   └── cafe_sales_dashboard.pbix     # Power BI dashboard file
│
├── notebooks/
│   └── ml_pipeline.ipynb             # ML model training and evaluation
│
├── models/
│   ├── best_model_linear_regression.joblib  # Saved best model
│   ├── feature_list.txt              # Features used in training
│   └── scaler.joblib                 # Saved StandardScaler
│
├── outputs/
│   └── model_comparison.csv          # MAE / RMSE / R² for all 3 models
│
├── screenshots/
│   ├── page1_executive_overview.png
│   ├── page2_product_analysis.png
│   ├── page3_time_analysis.png
│   └── page4_payment_location.png
│
├── README.md                         # ← You are here
├── requirements.txt                  # Python dependencies
├── .gitignore                        # Files excluded from Git
├── setup_instructions.md             # How to reproduce this project
├── project_summary.txt               # Plain-text project summary
└── LICENSE                           # MIT License

---

## 🔄 Pipeline Layers — Detailed

### Layer 1 — Bronze (Raw Ingestion)
**Script:** `scripts/bronze_ingestion.py`
**Output table:** `bronze.raw_cafe_sales`

Loads the raw CSV file (`dirty_cafe_sales.csv`) into PostgreSQL as-is. No cleaning is performed — the Bronze layer preserves the original data in its messy state, acting as a historical record. Uses `pandas` to read the CSV and `SQLAlchemy` + `psycopg2` to write to PostgreSQL.

---

### Layer 2 — Silver (Cleaning & Transformation)
**Script:** `scripts/silver_transformation.py`
**Input table:** `bronze.raw_cafe_sales`
**Output table:** `silver.cleaned_cafe_sales`

Pulls raw data from the Bronze layer and applies a full cleaning pipeline:
- Handles null/missing values
- Removes duplicate records
- Fixes data types (dates, numerics)
- Standardises text fields
- Validates business logic (e.g. no negative quantities)

---

### Layer 3 — Gold (Analytics-Ready Tables)
**SQL files:** `sql/gold/`
**Input:** `silver.cleaned_cafe_sales`
**Output:** 7 gold tables (see section below)

Transforms cleaned Silver data into purpose-built analytical tables. Each table is designed to answer specific business questions and power specific dashboard visuals or ML features.

---

### Layer 4 — Power BI Dashboard
**File:** `dashboard/cafe_sales_dashboard.pbix`
**Connected to:** PostgreSQL Gold schema

A 4-page interactive business intelligence dashboard:
| Page | Title | Key Visuals |
|------|-------|-------------|
| 1 | Executive Overview | KPI cards, revenue trend line, top products bar chart |
| 2 | Product Analysis | Product table, donut chart, revenue bar chart |
| 3 | Time Analysis | Daily/monthly trend lines, day-of-week heatmap |
| 4 | Payment & Location | Payment method breakdown, location revenue comparison |

---

### Layer 5 — Machine Learning
**Notebook:** `notebooks/ml_pipeline.ipynb`
**Input:** `gold.ml_features`
**Output:** `gold.sales_predictions`

Three regression models were trained to predict future daily revenue:
- **Linear Regression** — baseline model
- **Random Forest Regressor** — ensemble tree model
- **XGBoost Regressor** — gradient boosting model

Features used: date components (year, month, day, day_of_week), weekend flag, lag features (lag_1, lag_7), and rolling 7-day average.

The best-performing model was saved as `best_model_linear_regression.joblib` and used to generate 7-day and 30-day revenue forecasts, which were written back to `gold.sales_predictions` in PostgreSQL.

---

## 🥇 Gold Layer Tables

|----------------------------|---------------------------|----------------------------------------------------------------------------------|
| Table                      | Description               | Key Columns                                                                      |
|----------------------------|---------------------------|----------------------------------------------------------------------------------|
| `gold.daily_product_sales` | Daily sales per product   | date, item, quantity_sold, revenue                                               |
|----------------------------|---------------------------|----------------------------------------------------------------------------------|
| `gold.daily_sales_summary` | Daily business summary    | date, total_revenue, total_orders, avg_order_value, total_quantity               |
|----------------------------|---------------------------|----------------------------------------------------------------------------------|
| `gold.product_performance` | Product-level KPIs        | item, total_qty_sold, total_revenue, avg_price_per_unit, transaction_count       |
|----------------------------|---------------------------|----------------------------------------------------------------------------------|
| `gold.monthly_trends`      | Month-over-month analysis | year, month, revenue, order_count, quantity_sold, prev_month_revenue, growth_pct |
|----------------------------|---------------------------|----------------------------------------------------------------------------------|
| `gold.payment_analysis`    | Payment method breakdown  | payment_method, total_transactions, total_amount, avg_transaction_value          |
|----------------------------|---------------------------|----------------------------------------------------------------------------------|
| `gold.location_analysis`   | Revenue by location       | location, total_revenue, total_orders, total_quantity, avg_order_value           |
|----------------------------|---------------------------|----------------------------------------------------------------------------------|
| `gold.ml_features`         | Features for ML model     | transaction_date, daily_revenue, year, month, day, day_of_week, weekend_flag,    |
|                            |                           | lag_1, lag_7, rolling_avg_7                                                      |
|----------------------------|---------------------------|----------------------------------------------------------------------------------|
| `gold.sales_predictions`   | ML model output           | date, predicted_revenue, model_used                                              |
|----------------------------|---------------------------|----------------------------------------------------------------------------------|

---

## 📸 Dashboard Preview

### Page 1 — Executive Overview
![Executive Overview](screenshots/page1_executive_overview.png)

### Page 2 — Product Analysis
![Product Analysis](screenshots/page2_product_analysis.png)

### Page 3 — Time Analysis
![Time Analysis](screenshots/page3_time_analysis.png)

### Page 4 — Payment & Location Insights
![Payment & Location](screenshots/page4_payment_location.png)

---

## 🚀 How to Run This Project

### Prerequisites

Before you begin, make sure you have these installed:
- Python 3.10+ → [python.org](https://www.python.org/downloads/)
- PostgreSQL 15 → [postgresql.org](https://www.postgresql.org/download/)
- pgAdmin 4 → [pgadmin.org](https://www.pgadmin.org/download/)
- Power BI Desktop (Windows only) → [Microsoft Store](https://powerbi.microsoft.com/desktop/)
- Git → [git-scm.com](https://git-scm.com/)

---

### Step 1 — Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/cafe-sales-data-pipeline.git
cd cafe-sales-data-pipeline
````

### Step 2 — Set up a Python virtual environment

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate
```

### Step 3 — Install all Python dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Set up PostgreSQL

1. Open pgAdmin and connect to your local PostgreSQL server
2. Create a new database called `cafe_sales`
3. Create three schemas: `bronze`, `silver`, `gold`

```sql
CREATE SCHEMA bronze;
CREATE SCHEMA silver;
CREATE SCHEMA gold;
```

4. Update the connection string in each Python script to match your credentials:

```python
# Example connection string — update with your own details
engine = create_engine("postgresql://postgres:YOUR_PASSWORD@localhost:5432/cafe_sales")
```

### Step 5 — Run the pipeline in order

```bash
# Layer 1: Ingest raw CSV into Bronze
python scripts/bronze_ingestion.py

# Layer 2: Clean data into Silver
python scripts/silver_transformation.py
```

### Step 6 — Run Gold layer SQL

Open pgAdmin, connect to `cafe_sales`, and run the SQL files in `sql/gold/` in order.

### Step 7 — Run the ML notebook

Open and run `notebooks/ml_pipeline.ipynb` cell by cell in Jupyter or VS Code.

### Step 8 — Open the dashboard

1. Open `dashboard/cafe_sales_dashboard.pbix` in Power BI Desktop
2. Update the data source to point to your local PostgreSQL instance
3. Refresh the data

---

## 🔮 Future Improvements

1. **Apache Airflow** — Schedule and orchestrate the pipeline with DAGs instead of running scripts manually
2. **Docker** — Containerise the entire stack (PostgreSQL + Python environment) for one-command setup
3. **Streamlit App** — Build an interactive web app for the ML predictions, accessible without Power BI
4. **dbt (data build tool)** — Replace raw SQL Gold layer with dbt models for testing, documentation, and version control
5. **CI/CD Pipeline** — Add GitHub Actions to run data quality checks automatically on every push

---

## 👤 Author

**Sambal Agarwal**  
Aspiring Data Engineer | Data Engineering • Analytics • Machine Learning

- 🔗 GitHub: https://github.com/Sambal1234
- 💼 LinkedIn: https://www.linkedin.com/in/sambal-agarwal-843a43339/
- 📧 Email: sambalagarwal@gmail.com

> 🚀 Open to internships and entry-level roles in Data Engineering / Analytics

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
