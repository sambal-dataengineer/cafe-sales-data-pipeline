CREATE TABLE gold.payment_analysis AS
SELECT
	"Payment Method" AS payment_method,
	COUNT(*) AS total_transactions,
	SUM("Total Spent") AS total_amount,
	AVG("Total Spent") AS avg_transaction_value
FROM silver.cleaned_cafe_sales
GROUP BY "Payment Method"
ORDER BY total_amount DESC;