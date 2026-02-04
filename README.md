📊 Sales Conversion Analysis for Lead Management
📌 Project Overview

Many sales leads do not convert into customers, leading to wasted effort and reduced sales efficiency.
This project analyzes historical lead data to identify conversion patterns, predicts the probability of lead conversion using machine learning models, and visualizes sales funnel performance using Power BI.

The goal is to help sales teams prioritize high-quality leads, improve conversion rates, and make data-driven decisions.

🎯 Objectives

Analyze lead data to understand conversion behavior

Identify key factors influencing lead conversion

Build ML models to predict conversion probability

Assign lead priority scores (High / Medium / Low)

Visualize sales funnel and performance metrics using Power BI

🧾 Dataset Description

The dataset contains information about sales leads, their engagement, and conversion status.

Key Columns:

Lead Source – Source of the lead

Lead Origin – Origin category of the lead

TotalVisits – Number of website visits

Total Time Spent on Website – Engagement duration

Page Views Per Visit – Interaction depth

Last Activity – Most recent interaction

Lead Quality – Quality rating of the lead

Converted – Target variable (1 = Converted, 0 = Not Converted)

🛠️ Tools & Technologies Used

Python

Pandas, NumPy – Data manipulation

Matplotlib, Seaborn – Data visualization

Scikit-learn – Machine learning

Power BI – Dashboard & funnel visualization

Jupyter Notebook

Git & GitHub


🔍 Project Workflow

Problem Understanding

Data Loading & Understanding

Exploratory Data Analysis (EDA)

Data Preprocessing

Handling missing values

Encoding categorical variables

Feature scaling & imputation

Machine Learning Model Building

Logistic Regression

Decision Tree

Random Forest

Model Evaluation & Comparison

Lead Scoring & Priority Classification

Power BI Dashboard Creation

Insights & Recommendations

Machine Learning Models

Logistic Regression (Baseline model)

Decision Tree Classifier

Random Forest Classifier (Best performing)

Evaluation Metrics:

Accuracy

Precision

Recall

F1-score

ROC-AUC

🧮 Lead Scoring Logic

High Priority: Conversion Probability ≥ 0.7

Medium Priority: 0.4 ≤ Probability < 0.7

Low Priority: Probability < 0.4

This helps sales teams focus on leads most likely to convert.

📊 Power BI Dashboard

The Power BI dashboard includes:

Sales funnel analysis

Conversion rate by lead source

Lead priority distribution

Key performance indicators (KPIs)

High-priority lead table for action


📈 Key Insights

Higher website engagement increases conversion probability

Lead quality is a strong predictor of conversion

Certain lead sources perform significantly better

Major drop-offs occur at early sales stages

✅ Project Outcomes

Identified conversion patterns and bottlenecks

Built a predictive lead conversion model

Generated actionable lead priority scores

Created an interactive Power BI dashboard

Enabled data-driven sales decision-making

🚀 How to Run the Project

Clone the repository

Place Lead.csv inside the data/ folder

Run notebooks in order from notebooks/

Use the generated CSV for Power BI visualization

📌 Conclusion

This project demonstrates an end-to-end data science workflow—from raw data analysis to predictive modeling and business visualization—focused on improving sales conversion efficiency.