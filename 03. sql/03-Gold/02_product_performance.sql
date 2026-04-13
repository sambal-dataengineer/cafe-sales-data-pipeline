CREATE TABLE gold.product_performance AS
SELECT
	"Item" AS item,
	SUM("Quantity") AS total_qty_sold,
	SUM("Total Spent") AS total_revenue,
	AVG("Price Per Unit") AS avg_price_per_unit,
	COUNT(*) AS transaction_count
FROM silver.cleaned_cafe_sales
GROUP BY "Item"
ORDER BY total_revenue DESC;