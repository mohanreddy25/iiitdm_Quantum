# WESD Optimizer | Datathon 2.0

## Overview
WESD Optimizer is an AI-driven and Quantum-inspired execution intelligence dashboard for optimizing a 180,000 sq. ft. facility. It integrates Machine Learning for Lines Per Hour (LPH) regression, Clustering for SKU slotting, and heuristics (including simulated Quantum-AI and Reinforcement Learning modes) to minimize congestion and maximize operational efficiency.

## Features
- **3D Digital Twin**: Visualize warehouse and zone activity in 3D.
- **ML Insights**: Predictive LPH based on staffing levels and order volume.
- **Dynamic Slotting Engine**: Clustering-based approach for SKU slotting.
- **Intelligence Mode**: Switch between Classical Heuristics, Quantum-AI (QUBO), and RL Auto-Pilot.
- **Comprehensive Index Calculations**: API (Analytical Precision), OOI (Operational Optimization), IAI (Architectural Integrity), and System Synergy metrics.

## Setup Instructions

### 1. Prerequisites
Ensure you have Python 3.8+ installed.

### 2. Install Dependencies
Navigate to the project directory and install the required packages:
```bash
pip install -r requirements.txt
```

### 3. Run Locally
Run the Streamlit application using:
```bash
streamlit run app.py
```
The application will be accessible locally at `http://localhost:8501`.
