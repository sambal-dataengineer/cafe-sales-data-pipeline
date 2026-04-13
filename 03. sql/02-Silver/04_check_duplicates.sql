SELECT
	COUNT(*) AS total_rows,
	COUNT(DISTINCT "Transaction ID") AS unique_transactions
FROM silver.cleaned_cafe_sales;