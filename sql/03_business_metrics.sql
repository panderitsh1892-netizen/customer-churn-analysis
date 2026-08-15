-- 03_business_metrics.sql

-- Customer Lifetime Value (CLV) estimation (simplified)
-- CLV = Average Monthly Revenue * Average Lifespan
SELECT 
    product_tier,
    ROUND(AVG(monthly_charges), 2) as avg_monthly_revenue,
    ROUND(AVG(tenure_months), 2) as avg_lifespan_months,
    ROUND(AVG(monthly_charges) * AVG(tenure_months), 2) as estimated_clv
FROM customers
GROUP BY product_tier
ORDER BY estimated_clv DESC;

-- Monthly Recurring Revenue (MRR) impact of churn
SELECT 
    contract_type,
    SUM(monthly_charges) as total_mrr,
    SUM(CASE WHEN churned = 1 THEN monthly_charges ELSE 0 END) as lost_mrr,
    ROUND(SUM(CASE WHEN churned = 1 THEN monthly_charges ELSE 0 END) / SUM(monthly_charges) * 100, 2) as mrr_churn_rate_pct
FROM customers
GROUP BY contract_type
ORDER BY mrr_churn_rate_pct DESC;

-- Cohort retention analysis (simulated with tenure)
SELECT 
    CASE 
        WHEN tenure_months >= 12 THEN '1+ Year Cohort'
        ELSE '< 1 Year Cohort'
    END as cohort,
    COUNT(*) as initial_customers,
    SUM(CASE WHEN churned = 0 THEN 1 ELSE 0 END) as retained_customers,
    ROUND(CAST(SUM(CASE WHEN churned = 0 THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 2) as retention_rate_pct
FROM customers
GROUP BY cohort;

-- Revenue at risk from high-risk segments (e.g., late payments > 2)
SELECT 
    SUM(CASE WHEN num_late_payments > 2 AND churned = 0 THEN monthly_charges ELSE 0 END) as revenue_at_risk_mrr,
    COUNT(CASE WHEN num_late_payments > 2 AND churned = 0 THEN 1 END) as customers_at_risk
FROM customers;
