CREATE TABLE gold.monthly_trends AS
WITH monthly_data AS(
	SELECT
		EXTRACT(YEAR FROM "Transaction Date") AS year,
		EXTRACT(MONTH FROM "Transaction Date") AS month,
		SUM("Total Spent") AS revenue,
		COUNT(*) AS order_count,
		SUM("Quantity") AS quantity_sold
	FROM silver.cleaned_cafe_sales
	GROUP BY year, month
)
SELECT *,
	LAG(revenue) OVER(ORDER BY year, month) AS prev_month_revenue,
	ROUND(
		(
			(revenue - LAG(revenue) OVER(ORDER BY year, month)) 
			/NULLIF(LAG(revenue) OVER (ORDER BY year, month), 0))::Numeric, 2
	) AS growth_pct
FROM monthly_data
ORDER BY year, month;