import streamlit as st
import pandas as pd
import pickle

# Load model
with open("online_purchase_model.pkl", "rb") as f:
    model = pickle.load(f)

st.set_page_config(page_title="Online Purchase Prediction")

st.title("Online Purchase Prediction")

# Inputs
age = st.number_input("Age", min_value=18, max_value=100, value=25)
income = st.number_input("Income", min_value=10000, max_value=200000, value=60000)
time_on_app = st.number_input("Time on App", value=20.0)
discount = st.selectbox("Discount Availed", [0, 1])
clicks = st.number_input("Clicks", min_value=0, max_value=100, value=10)

if st.button("Predict"):
    input_data = pd.DataFrame(
        [[age, income, time_on_app, discount, clicks]],
        columns=['Age','Income','Time_On_App','Discount_Availed','Clicks']
    )

    result = model.predict(input_data)[0]

    if result == 1:
        st.success("User is likely to PURCHASE")
    else:
        st.warning("User is NOT likely to purchase")
