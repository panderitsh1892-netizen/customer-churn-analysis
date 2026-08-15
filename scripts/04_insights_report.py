import os
import pandas as pd
import sqlite3

def generate_report():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, 'data', 'customers.csv')
    output_dir = os.path.join(base_dir, 'outputs')
    
    df = pd.read_csv(data_path)
    
    total_customers = len(df)
    churn_rate = df['churned'].mean() * 100
    
    report = f"""Customer Churn Analysis - Insights Report
=========================================

1. EXECUTIVE SUMMARY
--------------------
Total Customers Analyzed: {total_customers}
Overall Churn Rate: {churn_rate:.2f}%
Average Tenure: {df['tenure_months'].mean():.1f} months
Average Monthly Revenue per User: ${df['monthly_charges'].mean():.2f}

2. TOP CHURN DRIVERS
--------------------
Based on our predictive modeling and exploratory data analysis, the key factors driving churn are:
- Contract Type: Customers on Month-to-month contracts churn at a significantly higher rate than those on 1-year or 2-year contracts.
- Payment Behavior: The number of late payments is highly correlated with churn risk.
- Support Experience: Customers who open multiple support tickets have a higher propensity to churn, indicating dissatisfaction.
- Tenure: Early-stage customers (0-6 months) show higher churn risk, highlighting the need for better onboarding.

3. BUSINESS RECOMMENDATIONS (Tailored for Subscription/Pay-as-you-go)
---------------------------------------------------------------------
- Incentivize Longer Contracts: Offer slight discounts or loyalty rewards to convert month-to-month customers to annual plans.
- Proactive Intervention: Deploy the Random Forest model to flag high-risk customers based on late payments and support tickets, triggering proactive outreach from the retention team.
- Onboarding Focus: Implement a structured 90-day onboarding program to increase engagement during the critical early tenure period.
- Payment Flexibility: For segments with high late payments (especially those paying via Cash), promote automated digital payment methods (like Mobile Money or Bank Transfer) to reduce involuntary churn.

4. NEXT STEPS
-------------
- Integrate the predictive model into the CRM system to score active customers daily.
- A/B test targeted retention offers on the top 10% highest-risk segment.
"""

    report_path = os.path.join(output_dir, 'insights_report.txt')
    with open(report_path, 'w') as f:
        f.write(report)
        
    print(f"Insights report generated at: {report_path}")

if __name__ == '__main__':
    generate_report()
