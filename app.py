import streamlit as st
import pickle
import numpy as np
st.write("MY FRAUD APP IS RUNNING")

model = pickle.load(open("fraud_model.pkl", "rb"))
st.title("Credit Card Fraud Detection")
st.write("Enter transaction details")
features = []
time = st.number_input("Time")
features.append(time)
for i in range(1, 29):
    value = st.number_input(f"V{i}")
    features.append(value)
amount = st.number_input("Amount")
features.append(amount)
if st.button("Predict"):
    data = np.array(features).reshape(1, -1)
    prediction = model.predict(data)
    if prediction[0] == 1:
        st.error("Fraud Transaction Detected")
    else:
        st.success("Legitimate Transaction")