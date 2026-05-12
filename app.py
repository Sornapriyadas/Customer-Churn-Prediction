import streamlit as st
import joblib
import numpy as np

# Load saved model
model = joblib.load("churn_model.pkl")

st.title("Customer Churn Prediction")

st.write("AI Internship Project")

# Inputs
gender = st.selectbox("Gender", ["Male", "Female"])

tenure = st.slider("Tenure", 0, 72)

monthly_charges = st.number_input("Monthly Charges", min_value=0.0)

# Convert gender into number
gender_value = 1 if gender == "Male" else 0

# Predict button
if st.button("Predict"):

    # Dummy input data
    input_data = np.array([[gender_value, 0, 0, 0, tenure,
                            0, 0, 0, 0, 0,
                            0, 0, 0, 0, 0,
                            0, 0, monthly_charges,
                            0, 0]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("Customer may leave the service.")
    else:
        st.success("Customer likely to stay.")