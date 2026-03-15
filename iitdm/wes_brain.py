import streamlit as st
import sqlite3
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import os

# ================= DATABASE CONNECTION =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "warehouse_wes.db")

def query_warehouse_data(sql_query):
    """Architectural Requirement: Using SQL JOINs instead of Pandas filtering."""
    conn = sqlite3.connect(DB_PATH)
    result = pd.read_sql_query(sql_query, conn)
    conn.close()
    return result

# ================= LPH PREDICTOR ENGINE =================
def train_lph_model():
    """Predicts Lines Per Hour (LPH) as required by PM Level 1."""
    # Step 1: JOIN Transactions with SKU Metadata to get zone-wise productivity
    query = """
    SELECT 
        t.operator_id, 
        t.zone_id, 
        sm.velocity_category, 
        sm.weight,
        t.pick_duration
    FROM transactions t
    JOIN sku_metadata sm ON t.sku_id = sm.sku_id
    """
    data = query_warehouse_data(query)
    
    # Feature Engineering for Regression
    data['velocity_num'] = data['velocity_category'].map({'Fast': 3, 'Medium': 2, 'Slow': 1})
    X = data[['velocity_num', 'weight']]
    y = data['pick_duration']
    
    # Train Model
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Report Performance
    preds = model.predict(X_test)
    r2 = r2_score(y_test, preds)
    mae = mean_squared_error(y_test, preds)
    
    return model, r2, mae

# ================= SUMMARY =================
# This layer provides the 'Brain' of the WES optimizer.
# Next, we will integrate this into the main Dashboard.
