
import streamlit as st
import pickle
import numpy as np

# Title
st.title("Years of Experience Salary Predictor")

# Load the model
# Matches your specific file: SalaryPrediction.pkl
model_filename = 'SalaryPrediction.pkl'

try:
    with open(model_filename, 'rb') as file:
        model = pickle.load(file)
except FileNotFoundError:
    st.error(f"❌ Error: The file '{model_filename}' was not found.")
    st.warning("Please ensure 'SalaryPrediction.pkl' is uploaded to the same GitHub folder.")
    st.stop()

# Input
experience = st.number_input("Enter Years of Experience:", min_value=0.0, step=0.1)

# Predict
if st.button("Predict Salary"):
    # Reshape input to 2D array
    prediction = model.predict(np.array([[experience]]))
    st.success(f"Predicted Salary: {prediction[0]:,.2f}")
