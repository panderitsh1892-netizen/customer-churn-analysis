import sqlite3
import pandas as pd
import os

def run_sql_file(cursor, filepath):
    with open(filepath, 'r') as file:
        sql_script = file.read()
    
    # Split by semicolon and run each query
    queries = [q.strip() for q in sql_script.split(';') if q.strip()]
    for i, query in enumerate(queries):
        try:
            print(f"--- Query {i+1} from {os.path.basename(filepath)} ---")
            df = pd.read_sql_query(query, cursor.connection)
            print(df.to_string())
            print("\n")
        except Exception as e:
            print(f"Error running query: {e}")

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, 'data', 'customers.csv')
    sql_dir = os.path.join(base_dir, 'sql')
    
    # Load data
    df = pd.read_csv(data_path)
    
    # Create in-memory SQLite database
    conn = sqlite3.connect(':memory:')
    df.to_sql('customers', conn, index=False)
    cursor = conn.cursor()
    
    # Run SQL files
    sql_files = sorted([f for f in os.listdir(sql_dir) if f.endswith('.sql')])
    for sql_file in sql_files:
        print(f"========== Executing {sql_file} ==========")
        run_sql_file(cursor, os.path.join(sql_dir, sql_file))
        
    conn.close()

if __name__ == '__main__':
    main()
