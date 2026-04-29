import streamlit as st
import pandas as pd
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("💳 PhonePe Fraud Detection System")

amount = st.number_input("Transaction Amount", min_value=1)
hour = st.slider("Transaction Hour", 0, 23)
device = st.selectbox("Device", ["Android", "iOS"])
merchant = st.selectbox("Merchant", ["Recharge", "Shopping", "Bills"])

input_data = pd.DataFrame({
    "amount": [amount],
    "hour": [hour],
    "is_night": [1 if hour < 6 else 0],
    "high_amount": [1 if amount > 5000 else 0],
    "device_iOS": [1 if device == "iOS" else 0],
    "merchant_Shopping": [1 if merchant == "Shopping" else 0],
    "merchant_Bills": [1 if merchant == "Bills" else 0],
})

if st.button("Check Fraud"):
    result = model.predict(input_data)[0]
    
    if result == 1:
        st.error("🚨 Fraudulent Transaction")
    else:
        st.success("✅ Safe Transaction")