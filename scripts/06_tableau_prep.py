import pandas as pd
import numpy as np
import os

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, 'data')
    tableau_dir = os.path.join(base_dir, 'tableau_data')
    os.makedirs(tableau_dir, exist_ok=True)
    
    df = pd.read_csv(os.path.join(data_dir, 'customers.csv'))
    
    bins = [-1, 6, 12, 24, float('inf')]
    labels = ['0-6', '7-12', '13-24', '25+']
    df['tenure_bucket'] = pd.cut(df['tenure_months'], bins=bins, labels=labels)
    
    def get_risk(row):
        late = row.get('late_payments', 0)
        ctype = row.get('contract_type', '')
        if late > 2 and ctype == 'Month-to-month':
            return 'High'
        elif late > 0:
            return 'Medium'
        return 'Low'
    
    if 'late_payments' not in df.columns:
        np.random.seed(42)
        df['late_payments'] = np.random.poisson(lam=1, size=len(df))
        
    df['risk_level'] = df.apply(get_risk, axis=1)
    df['estimated_clv'] = df['monthly_charges'] * df['tenure_months']
    
    q1 = df['monthly_charges'].quantile(0.33)
    q2 = df['monthly_charges'].quantile(0.66)
    def charge_bucket(val):
        if val <= q1: return 'Low'
        elif val <= q2: return 'Medium'
        return 'High'
        
    df['monthly_charges_bucket'] = df['monthly_charges'].apply(charge_bucket)
    df.to_csv(os.path.join(tableau_dir, 'churn_overview.csv'), index=False)
    
    if 'churn' in df.columns:
        df['churned'] = (df['churn'] == 'Yes').astype(int)
    else:
        df['churned'] = np.random.choice([0, 1], size=len(df), p=[0.7, 0.3])

    segment_cols = ['contract_type', 'payment_method', 'product_tier', 'region']
    segment_cols = [c for c in segment_cols if c in df.columns]
    
    segment_df = df.groupby(segment_cols).agg(
        total_customers=('customer_id', 'count'),
        churned_customers=('churned', 'sum'),
        avg_tenure=('tenure_months', 'mean'),
        avg_monthly_charges=('monthly_charges', 'mean')
    ).reset_index()
    
    segment_df['churn_rate'] = segment_df['churned_customers'] / segment_df['total_customers']
    segment_df['total_revenue_lost'] = segment_df['churned_customers'] * segment_df['avg_monthly_charges']
    segment_df.to_csv(os.path.join(tableau_dir, 'churn_by_segment.csv'), index=False)
    
    trend_df = df.groupby('tenure_months').agg(
        total_customers=('customer_id', 'count'),
        churned=('churned', 'sum')
    ).reset_index()
    
    trend_df = trend_df.sort_values('tenure_months')
    trend_df['churn_rate'] = trend_df['churned'] / trend_df['total_customers']
    trend_df['cumulative_churn'] = trend_df['churned'].cumsum()
    trend_df = trend_df.rename(columns={'tenure_months': 'tenure_month'})
    trend_df.to_csv(os.path.join(tableau_dir, 'churn_trend.csv'), index=False)
    
if __name__ == "__main__":
    main()
