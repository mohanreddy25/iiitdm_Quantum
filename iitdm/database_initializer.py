import sqlite3
import pandas as pd
import os

def initialize_database():
    db_path = "c:\\Users\\vasee\\Desktop\\amaravatizip\\amaravati\\warehouse_wes.db"
    csv_dir = "c:\\Users\\vasee\\Desktop\\amaravatizip\\amaravati\\"
    
    # 1. Connect to (or create) the local SQLite database
    conn = sqlite3.connect(db_path)
    print("Connected to SQLite successfully.")
    
    # 2. List of files to ingest from the Data Pack
    data_files = {
        'transactions': 'Transaction_History_40k.csv',
        'staffing': 'Staffing_Logs.csv',
        'layout': 'Warehouse_Layout_Coordinates.csv',
        'sku_metadata': 'Master_SKU_Metadata.csv'
    }
    
    # 3. Ingest each CSV into a SQL table
    for table_name, file_name in data_files.items():
        file_path = os.path.join(csv_dir, file_name)
        if os.path.exists(file_path):
            try:
                # Standardizing column names (Lowercase & underscores as per PDF requirement)
                df = pd.read_csv(file_path)
                df.columns = [c.replace(' ', '_').lower() for c in df.columns]
                
                # Write to SQL
                df.to_sql(table_name, conn, if_exists='replace', index=False)
                print(f"Successfully ingested {table_name} ({len(df)} rows)")
            except Exception as e:
                print(f"Error loading {file_name}: {e}")
        else:
            print(f"File missing: {file_name}")
            # Create a mock table if file is missing so the code doesn't crash during development
            if table_name == 'transactions':
                conn.execute("CREATE TABLE IF NOT EXISTS transactions (timestamp TEXT, sku_id TEXT, pick_duration REAL, operator_id TEXT, zone_id TEXT)")
    
    conn.close()
    print("Database setup complete.")

if __name__ == "__main__":
    initialize_database()
