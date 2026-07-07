import streamlit as st
import requests

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Telecom Customer Churn Prediction",
    page_icon="📞",
    layout="wide"
)

st.title("📞 Telecom Customer Churn Prediction")
st.write("Enter the customer's information below and click **Predict**.")

# ==========================================
# Customer Information
# ==========================================

col1, col2 = st.columns(2)

with col1:

    state = st.text_input("State", value="NJ")

    account_length = st.number_input(
        "Account Length",
        min_value=0,
        value=137
    )

    area_code = st.selectbox(
        "Area Code",
        [408, 415, 510]
    )

    international_plan = st.selectbox(
        "International Plan",
        ["Yes", "No"]
    )

    voice_mail_plan = st.selectbox(
        "Voice Mail Plan",
        ["Yes", "No"]
    )

    number_vmail_messages = st.number_input(
        "Number of Voice Mail Messages",
        min_value=0,
        value=0
    )

    total_day_minutes = st.number_input(
        "Total Day Minutes",
        value=243.4
    )

    total_day_calls = st.number_input(
        "Total Day Calls",
        value=114
    )

    total_day_charge = st.number_input(
        "Total Day Charge",
        value=41.38
    )


with col2:

    total_eve_minutes = st.number_input(
        "Total Evening Minutes",
        value=121.2
    )

    total_eve_calls = st.number_input(
        "Total Evening Calls",
        value=110
    )

    total_eve_charge = st.number_input(
        "Total Evening Charge",
        value=10.30
    )

    total_night_minutes = st.number_input(
        "Total Night Minutes",
        value=162.6
    )

    total_night_calls = st.number_input(
        "Total Night Calls",
        value=104
    )

    total_night_charge = st.number_input(
        "Total Night Charge",
        value=7.32
    )

    total_intl_minutes = st.number_input(
        "Total International Minutes",
        value=12.2
    )

    total_intl_calls = st.number_input(
        "Total International Calls",
        value=3
    )

    total_intl_charge = st.number_input(
        "Total International Charge",
        value=3.29
    )

    customer_service_calls = st.number_input(
        "Customer Service Calls",
        min_value=0,
        value=1
    )

# ==========================================
# Predict Button
# ==========================================

if st.button("Predict Churn"):

    payload = {

        "State": state,
        "Account_length": account_length,
        "Area_code": area_code,
        "International_plan": international_plan,
        "Voice_mail_plan": voice_mail_plan,
        "Number_vmail_messages": number_vmail_messages,
        "Total_day_minutes": total_day_minutes,
        "Total_day_calls": total_day_calls,
        "Total_day_charge": total_day_charge,
        "Total_eve_minutes": total_eve_minutes,
        "Total_eve_calls": total_eve_calls,
        "Total_eve_charge": total_eve_charge,
        "Total_night_minutes": total_night_minutes,
        "Total_night_calls": total_night_calls,
        "Total_night_charge": total_night_charge,
        "Total_intl_minutes": total_intl_minutes,
        "Total_intl_calls": total_intl_calls,
        "Total_intl_charge": total_intl_charge,
        "Customer_service_calls": customer_service_calls

    }

    try:

        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload
        )

        if response.status_code == 200:

            result = response.json()

            st.success("Prediction Completed!")

            if result["Prediction"] == "Churn":
                st.error("⚠️ Customer is likely to Churn")
            else:
                st.success("✅ Customer is likely to Stay")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Churn Probability",
                    f"{result['Churn Probability']}%"
                )

            with col2:
                st.metric(
                    "No Churn Probability",
                    f"{result['No Churn Probability']}%"
                )

        else:
            st.error(response.json()["detail"])

    except requests.exceptions.ConnectionError:

        st.error(
            "Cannot connect to FastAPI.\n\n"
            "Please start the FastAPI server first using:\n\n"
            "uvicorn api:app --reload"
        )

    except Exception as e:

        st.error(str(e))