import streamlit as st
import numpy as np
import pickle

# Load the trained model
model = pickle.load(open("lr_model.pkl", "rb"))

# Page config
st.set_page_config(page_title="Used Car Price Prediction", 
                   page_icon="🚗",
                    layout="centered")

# Title and Image
st.image("images/price.png")
st.title("Nilay's Used Car Price Prediction App")

# User Inputs
age = st.number_input("Enter car age (years)", min_value=0, max_value=100, value=None)
km = st.number_input("Enter kilometers (Kms)", min_value=2000, max_value=1000000, value=None)
power = st.number_input("Enter engine power", min_value=50, max_value=500, value=None)

# Predict Button
if st.button("Predict Price"):
    data = np.array([age, km, power])
    result = np.round(model.predict([data]))#[[age, km, power]]
    st.success(f"💰 Predicted car price is Rs. {result[0]:,.0f}")
