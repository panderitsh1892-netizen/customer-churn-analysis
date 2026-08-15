-- 01_data_exploration.sql

-- Total customers, churn rate, avg tenure
SELECT 
    COUNT(*) as total_customers,
    ROUND(CAST(SUM(churned) AS FLOAT) / COUNT(*) * 100, 2) as churn_rate_pct,
    ROUND(AVG(tenure_months), 2) as avg_tenure_months
FROM customers;

-- Customer count by contract type
SELECT 
    contract_type,
    COUNT(*) as customer_count,
    ROUND(CAST(COUNT(*) AS FLOAT) / (SELECT COUNT(*) FROM customers) * 100, 2) as pct_of_total
FROM customers
GROUP BY contract_type
ORDER BY customer_count DESC;

-- Churn rate by payment method
SELECT 
    payment_method,
    COUNT(*) as total_customers,
    SUM(churned) as churned_customers,
    ROUND(CAST(SUM(churned) AS FLOAT) / COUNT(*) * 100, 2) as churn_rate_pct
FROM customers
GROUP BY payment_method
ORDER BY churn_rate_pct DESC;
