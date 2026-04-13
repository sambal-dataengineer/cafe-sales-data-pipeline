CREATE TABLE gold.location_analysis AS
SELECT
	"Location" AS location,
	SUM("Total Spent") AS total_revenue,
	COUNT(*) AS total_orders,
	SUM("Quantity") AS total_quantity,
	AVG("Total Spent") AS avg_order_value
FROM silver.cleaned_cafe_sales
GROUP BY "Location"
ORDER BY total_revenue DESC;