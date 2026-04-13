CREATE TABLE gold.daily_product_sales AS
SELECT
	DATE("Transaction Date") AS date,
	"Item",
	SUM("Quantity") AS quantity_sold,
	SUM("Total Spent") AS revenue
FROM silver.cleaned_cafe_sales
GROUP BY DATE("Transaction Date"), "Item";