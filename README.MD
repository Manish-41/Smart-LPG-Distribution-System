Smart LPG Distribution & Booking Pattern Analysis System
Overview

This project presents an AI-driven system for analyzing LPG booking patterns and optimizing cylinder distribution. The system combines Machine Learning, Anomaly Detection, and Optimization Algorithms to identify abnormal booking behavior, predict demand, and fairly distribute limited LPG cylinders across different areas.

The project is implemented using Python, Machine Learning, and an interactive dashboard built with Streamlit.

The goal is to simulate a smart LPG monitoring and distribution system that could help governments and LPG agencies prevent shortages, hoarding, and unfair distribution.

Problem Statement

During LPG shortages, problems often occur such as:

Some consumers booking cylinders unusually frequently

Hoarding of cylinders

Delays in supply distribution

Uneven allocation across areas

This project builds a data-driven solution that:

Analyzes consumer booking patterns

Detects suspicious or abnormal usage

Predicts LPG demand

Optimizes distribution when supply is limited

Dataset

A synthetic but realistic dataset was created for this project.

Dataset Size

500 rows × 8 columns

Features

Feature	Description
Consumer_ID	Unique consumer identifier
Area	Area code
Area_type	Locality name (Rajiv Nagar, Gandhi Chowk, etc.)
Household_members	Number of members in household
Bookings_per_month	LPG booking frequency
Days_between_bookings	Average days between bookings
Dealer_stock	Cylinders available with dealer
Delivery_delay_days	Delay in delivery

The dataset simulates real LPG usage patterns and supply constraints.

Machine Learning Components
1. Booking Pattern Analysis

Consumer booking data is analyzed to understand:

Booking frequency

Household size impact

Delivery delays

Dealer stock trends

This helps identify demand patterns across regions.

2. Anomaly Detection

An Isolation Forest model is used to detect unusual booking behavior.

Purpose:

Detect consumers booking excessively

Identify possible hoarding or fraudulent activity

Flag suspicious booking patterns

Output categories:

Normal usage

High usage

Suspicious behavior

3. Demand Prediction Model

A machine learning model predicts expected LPG demand based on:

Household size

Booking frequency

Delivery delays

Dealer stock levels

This helps forecast future LPG requirements.

4. Smart Distribution Optimization

When LPG supply is limited, the system uses a Knapsack optimization algorithm to determine:

Which areas should receive cylinders first

How to maximize coverage with limited supply

The algorithm ensures:

Fair allocation

Maximum household coverage

Reduced supply imbalance

Interactive Dashboard

An interactive dashboard built with Streamlit allows users to explore the system.

Dashboard Features:

Consumer Analytics

Household size vs booking frequency

Area-wise demand visualization

Delivery delay analysis

Fraud Detection

Detect abnormal LPG booking behavior

Highlight suspicious consumers

Demand Insights

Area-wise demand distribution

Stock vs demand comparison

Smart Distribution Optimizer

Users can input:

Total cylinders available

The system then calculates:

Which areas should receive supply first

Optimal distribution plan using the Knapsack algorithm

Technologies Used

Programming & ML

Python

Pandas

NumPy

Scikit-learn

Visualization

Matplotlib

Streamlit

Model Saving

Joblib

Development Environment

Jupyter Notebook

VS Code

Project Structure
LPG_Smart_Distribution_Project
│
├── data
│   └── lpg_smart_distribution_locality_named.csv
│
├── models
│   ├── anomaly_model.pkl
│   ├── demand_model.pkl
│   └── scaler.pkl
│
├── notebooks
│   └── LPG_analysis.ipynb
│
├── app.py
│
└── README.md
How to Run the Project
1. Clone the Repository
git clone https://github.com/your-username/LPG-Smart-Distribution-System.git
2. Install Dependencies
pip install pandas numpy scikit-learn streamlit matplotlib joblib
3. Run the Dashboard
streamlit run app.py

The dashboard will open in your browser.

Example Use Case

Scenario:

A distributor has only 300 LPG cylinders available due to supply shortage.

The system will:

Analyze demand across areas

Identify suspicious booking patterns

Optimize cylinder distribution

Suggest priority areas for delivery

Key Highlights

End-to-end Machine Learning pipeline

Realistic dataset simulation

Fraud detection using Isolation Forest

Optimization using Knapsack algorithm

Interactive decision-making dashboard

Future Improvements

Possible enhancements:

Real-time LPG booking data integration

Deep learning demand prediction models

Geographic mapping of distribution

Government supply chain integration

Mobile application for monitoring

Conclusion

This project demonstrates how machine learning and optimization algorithms can improve public resource distribution systems.

By combining booking analytics, anomaly detection, demand prediction, and optimization, the system provides a smart decision support tool for LPG distribution management.
