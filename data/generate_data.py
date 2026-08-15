import pandas as pd
import numpy as np
from faker import Faker
import random
import os

def generate_data(num_rows=5000):
    np.random.seed(42)
    random.seed(42)
    fake = Faker()

    data = {
        'customer_id': [fake.unique.uuid4()[:8] for _ in range(num_rows)],
        'gender': np.random.choice(['Male', 'Female'], size=num_rows),
        'age': np.random.randint(18, 80, size=num_rows),
        'tenure_months': np.random.randint(1, 72, size=num_rows),
        'contract_type': np.random.choice(
            ['Month-to-month', 'One year', 'Two year'], 
            size=num_rows, p=[0.55, 0.25, 0.20]
        ),
        'payment_method': np.random.choice(
            ['Credit card', 'Bank transfer', 'Mobile money', 'Cash'], 
            size=num_rows, p=[0.25, 0.25, 0.40, 0.10]
        ),
        'product_tier': np.random.choice(
            ['Basic', 'Standard', 'Premium'], 
            size=num_rows, p=[0.5, 0.3, 0.2]
        ),
        'region': np.random.choice(
            ['Urban', 'Semi-urban', 'Rural'], 
            size=num_rows, p=[0.4, 0.3, 0.3]
        ),
        'referral_source': np.random.choice(
            ['Agent', 'Online', 'Walk-in'], 
            size=num_rows, p=[0.6, 0.3, 0.1]
        )
    }

    df = pd.DataFrame(data)

    # Base Monthly charges depending on tier
    tier_base_price = {'Basic': 15, 'Standard': 30, 'Premium': 60}
    df['monthly_charges'] = df['product_tier'].map(tier_base_price) * np.random.uniform(0.8, 1.2, size=num_rows)
    df['total_charges'] = df['monthly_charges'] * df['tenure_months']

    # Introduce missing values for realism
    df.loc[df.sample(frac=0.01).index, 'total_charges'] = np.nan

    # Behavior
    df['num_support_tickets'] = np.random.poisson(lam=1.5, size=num_rows)
    df['num_late_payments'] = np.random.poisson(lam=1.0, size=num_rows)
    df['days_since_last_payment'] = np.random.randint(0, 60, size=num_rows)

    # Churn probability calculation (logistic function)
    # Higher churn: month-to-month, late payments, high tickets, rural (example)
    score = -2.0
    
    score += (df['contract_type'] == 'Month-to-month') * 1.5
    score += (df['contract_type'] == 'Two year') * (-1.5)
    score += df['num_late_payments'] * 0.4
    score += df['num_support_tickets'] * 0.3
    score += (df['tenure_months'] < 6) * 1.0
    score += (df['tenure_months'] > 24) * (-1.0)
    score += (df['payment_method'] == 'Cash') * 0.5
    
    prob = 1 / (1 + np.exp(-score))
    
    df['churned'] = np.random.binomial(1, prob)

    output_dir = os.path.dirname(os.path.abspath(__file__))
    df.to_csv(os.path.join(output_dir, 'customers.csv'), index=False)
    print(f"Generated {num_rows} rows of data at {output_dir}/customers.csv")

if __name__ == '__main__':
    generate_data()
