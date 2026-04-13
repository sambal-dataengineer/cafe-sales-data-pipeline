CREATE TABLE gold.ml_features AS
with base AS (
	SELECT
		DATE("Transaction Date") AS transaction_date,
		SUM("Total Spent") AS daily_revenue,
		SUM("Quantity") AS daily_quantity
	FROM silver.cleaned_cafe_sales
	GROUP BY DATE("Transaction Date")
),

features AS (
	SELECT
		transaction_date,
		daily_revenue,
		daily_quantity,

		EXTRACT(YEAR FROM transaction_date) AS year,
		EXTRACT(MONTH FROM transaction_date) AS month,
		EXTRACT(DAY FROM transaction_date) AS day,
		EXTRACT(DOW FROM transaction_date) AS day_of_week,

		CASE
			WHEN EXTRACT(DOW FROM transaction_date) IN (0,6) THEN 1
			ELSE 0
		END AS weekend_flag,

		LAG(daily_revenue, 1) OVER (ORDER BY transaction_date) AS lag_1,
		LAG(daily_revenue, 7) OVER (ORDER BY transaction_date) AS lag_7,

		AVG(daily_revenue) OVER (
			ORDER BY transaction_date
			ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
		) AS rolling_avg_7
	
	FROM base
)
SELECT *
FROM features
WHERE lag_1 IS NOT NULL