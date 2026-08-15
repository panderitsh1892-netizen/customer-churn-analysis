import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_theme(style="whitegrid")

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, 'data', 'customers.csv')
    viz_dir = os.path.join(base_dir, 'visualizations')
    
    # Load data
    df = pd.read_csv(data_path)
    
    # 1. Churn Distribution
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x='churned', palette='Set2')
    plt.title('Churn Distribution')
    plt.xlabel('Churned (0 = No, 1 = Yes)')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(os.path.join(viz_dir, 'churn_distribution.png'))
    plt.close()
    
    # 2. Churn by Contract
    plt.figure(figsize=(8, 5))
    sns.barplot(data=df, x='contract_type', y='churned', palette='Blues_d')
    plt.title('Churn Rate by Contract Type')
    plt.ylabel('Churn Rate')
    plt.tight_layout()
    plt.savefig(os.path.join(viz_dir, 'churn_by_contract.png'))
    plt.close()
    
    # 3. Churn by Payment Method
    plt.figure(figsize=(10, 5))
    sns.barplot(data=df, x='payment_method', y='churned', palette='Purples_d')
    plt.title('Churn Rate by Payment Method')
    plt.ylabel('Churn Rate')
    plt.tight_layout()
    plt.savefig(os.path.join(viz_dir, 'churn_by_payment_method.png'))
    plt.close()
    
    # 4. Tenure Distribution
    plt.figure(figsize=(10, 5))
    sns.histplot(data=df, x='tenure_months', hue='churned', multiple='stack', bins=30, palette='Set2')
    plt.title('Tenure Distribution by Churn Status')
    plt.xlabel('Tenure (Months)')
    plt.tight_layout()
    plt.savefig(os.path.join(viz_dir, 'tenure_distribution.png'))
    plt.close()
    
    # 5. Monthly Charges Comparison
    plt.figure(figsize=(8, 6))
    sns.boxplot(data=df, x='churned', y='monthly_charges', palette='Set2')
    plt.title('Monthly Charges vs Churn')
    plt.xlabel('Churned')
    plt.ylabel('Monthly Charges')
    plt.tight_layout()
    plt.savefig(os.path.join(viz_dir, 'monthly_charges_comparison.png'))
    plt.close()
    
    # 6. Correlation Heatmap
    plt.figure(figsize=(10, 8))
    numeric_df = df.select_dtypes(include=['float64', 'int64']).dropna()
    corr = numeric_df.corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig(os.path.join(viz_dir, 'correlation_heatmap.png'))
    plt.close()
    
    print("EDA completed and visualizations saved.")

if __name__ == '__main__':
    main()
