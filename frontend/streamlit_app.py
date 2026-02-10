import streamlit as st
import requests

st.set_page_config(page_title="Customer Churn Prediction", layout="centered")

st.title("📊 Customer Churn Prediction App")

st.write("Enter customer details to predict churn")

state = st.text_input("State")
account_length = st.number_input("Account Length", min_value=0)
area_code = st.number_input("Area Code", min_value=0)
international_plan = st.selectbox("International Plan", ["yes", "no"])
voice_mail_plan = st.selectbox("Voice Mail Plan", ["yes", "no"])
number_vmail_messages = st.number_input("Number of Voicemail Messages", min_value=0)

total_day_minutes = st.number_input("Total Day Minutes", min_value=0.0)
total_day_calls = st.number_input("Total Day Calls", min_value=0)
total_day_charge = st.number_input("Total Day Charge", min_value=0.0)

total_eve_minutes = st.number_input("Total Evening Minutes", min_value=0.0)
total_eve_calls = st.number_input("Total Evening Calls", min_value=0)
total_eve_charge = st.number_input("Total Evening Charge", min_value=0.0)

total_night_minutes = st.number_input("Total Night Minutes", min_value=0.0)
total_night_calls = st.number_input("Total Night Calls", min_value=0)
total_night_charge = st.number_input("Total Night Charge", min_value=0.0)

total_intl_minutes = st.number_input("Total International Minutes", min_value=0.0)
total_intl_calls = st.number_input("Total International Calls", min_value=0)
total_intl_charge = st.number_input("Total International Charge", min_value=0.0)

number_customer_service_calls = st.number_input(
    "Number of Customer Service Calls", min_value=0
)

if st.button("Predict Churn"):
    payload = {
        "state": state,
        "account_length": account_length,
        "area_code": area_code,
        "international_plan": international_plan,
        "voice_mail_plan": voice_mail_plan,
        "number_vmail_messages": number_vmail_messages,
        "total_day_minutes": total_day_minutes,
        "total_day_calls": total_day_calls,
        "total_day_charge": total_day_charge,
        "total_eve_minutes": total_eve_minutes,
        "total_eve_calls": total_eve_calls,
        "total_eve_charge": total_eve_charge,
        "total_night_minutes": total_night_minutes,
        "total_night_calls": total_night_calls,
        "total_night_charge": total_night_charge,
        "total_intl_minutes": total_intl_minutes,
        "total_intl_calls": total_intl_calls,
        "total_intl_charge": total_intl_charge,
        "number_customer_service_calls": number_customer_service_calls,
    }

    response = requests.post("http://127.0.0.1:8000/predict", json=payload)

    if response.status_code == 200:
        result = response.json()["churn_prediction"]
        if result == 1:
            st.error("❌ Customer is likely to CHURN")
        else:
            st.success("✅ Customer is NOT likely to churn")
    else:
        st.warning("⚠️ Backend not responding")
