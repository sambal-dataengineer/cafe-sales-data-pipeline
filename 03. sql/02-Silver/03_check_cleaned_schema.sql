SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'silver'
AND table_name = 'cleaned_cafe_sales';