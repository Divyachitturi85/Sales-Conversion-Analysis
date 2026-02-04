import streamlit as st
import pandas as pd
import pickle
import numpy as np

# Load saved objects
model = pickle.load(open('model.pkl', 'rb'))
imputer = pickle.load(open('imputer.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))
columns = pickle.load(open('columns.pkl', 'rb'))

st.set_page_config(page_title="Lead Conversion Predictor", layout="centered")

st.title("📊 Lead Conversion Prediction App")
st.write("Predict the probability of lead conversion and assign priority.")


## 🧾 User Input Section
st.header("Enter Lead Details")

total_visits = st.number_input("Total Visits", min_value=0)
time_spent = st.number_input("Total Time Spent on Website", min_value=0)
page_views = st.number_input("Page Views Per Visit", min_value=0.0)

lead_source = st.selectbox("Lead Source", ["Direct Traffic", "Organic Search", "Google Ads", "Referral"])



## 🔮 Prediction
if st.button("Predict Conversion"):
    input_data = {
        'TotalVisits': total_visits,
        'Total Time Spent on Website': time_spent,
        'Page Views Per Visit': page_views
    }

    # Create DataFrame
    input_df = pd.DataFrame([input_data])

    # Add missing columns
    for col in columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[columns]

    # Preprocess
    input_df = imputer.transform(input_df)
    input_df = scaler.transform(input_df)

    # Predict
    prob = model.predict_proba(input_df)[0][1]

    # Priority logic
    if prob >= 0.7:
        priority = "🔥 High Priority"
    elif prob >= 0.4:
        priority = "⚠️ Medium Priority"
    else:
        priority = "❄️ Low Priority"

    st.success(f"Conversion Probability: {prob:.2f}")
    st.info(f"Lead Priority: {priority}")
