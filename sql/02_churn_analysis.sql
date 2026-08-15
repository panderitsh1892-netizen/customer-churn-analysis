-- 02_churn_analysis.sql

-- Churn rate by tenure buckets
SELECT 
    CASE 
        WHEN tenure_months BETWEEN 0 AND 6 THEN '0-6 months'
        WHEN tenure_months BETWEEN 7 AND 12 THEN '7-12 months'
        WHEN tenure_months BETWEEN 13 AND 24 THEN '13-24 months'
        ELSE '25+ months'
    END as tenure_bucket,
    COUNT(*) as total_customers,
    ROUND(CAST(SUM(churned) AS FLOAT) / COUNT(*) * 100, 2) as churn_rate_pct
FROM customers
GROUP BY tenure_bucket
ORDER BY 
    CASE tenure_bucket
        WHEN '0-6 months' THEN 1
        WHEN '7-12 months' THEN 2
        WHEN '13-24 months' THEN 3
        ELSE 4
    END;

-- Average monthly charges for churned vs non-churned
SELECT 
    churned,
    ROUND(AVG(monthly_charges), 2) as avg_monthly_charges,
    ROUND(AVG(total_charges), 2) as avg_total_charges
FROM customers
GROUP BY churned;

-- Top 10 highest-risk customer profiles
SELECT 
    contract_type,
    payment_method,
    product_tier,
    COUNT(*) as total_customers,
    ROUND(CAST(SUM(churned) AS FLOAT) / COUNT(*) * 100, 2) as churn_rate_pct
FROM customers
GROUP BY contract_type, payment_method, product_tier
HAVING COUNT(*) > 50
ORDER BY churn_rate_pct DESC
LIMIT 10;

-- Running total of churned customers by month (simulated as tenure)
SELECT 
    tenure_months,
    churned_in_month,
    SUM(churned_in_month) OVER (ORDER BY tenure_months) as running_total_churned
FROM (
    SELECT 
        tenure_months,
        SUM(churned) as churned_in_month
    FROM customers
    GROUP BY tenure_months
)
ORDER BY tenure_months
LIMIT 24;

-- CTE showing churn rate by region and product tier combination
WITH RegionTierStats AS (
    SELECT 
        region,
        product_tier,
        COUNT(*) as total_customers,
        SUM(churned) as churned_customers
    FROM customers
    GROUP BY region, product_tier
)
SELECT 
    region,
    product_tier,
    total_customers,
    churned_customers,
    ROUND(CAST(churned_customers AS FLOAT) / total_customers * 100, 2) as churn_rate_pct
FROM RegionTierStats
ORDER BY churn_rate_pct DESC;
