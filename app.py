from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pathlib import Path
import joblib
import pandas as pd

# ==========================================
# Create FastAPI App
# ==========================================

app = FastAPI(
    title="Telecom Customer Churn Prediction API",
    version="1.0"
)

# ==========================================
# Load Model and Encoders
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "models" / "telecom_churn_model.pkl")

state_encoder = joblib.load(BASE_DIR / "models" / "state_encoder.joblib")

voice_encoder = joblib.load(BASE_DIR / "models" / "voice_encoder.joblib")

intl_encoder = joblib.load(BASE_DIR / "models" / "intl_encoder.joblib")

print("✅ Model Loaded Successfully")
print("✅ Encoders Loaded Successfully")


# ==========================================
# Input Schema
# ==========================================

class Customer(BaseModel):

    State: str
    Account_length: int
    Area_code: int
    International_plan: str
    Voice_mail_plan: str
    Number_vmail_messages: int
    Total_day_minutes: float
    Total_day_calls: int
    Total_day_charge: float
    Total_eve_minutes: float
    Total_eve_calls: int
    Total_eve_charge: float
    Total_night_minutes: float
    Total_night_calls: int
    Total_night_charge: float
    Total_intl_minutes: float
    Total_intl_calls: int
    Total_intl_charge: float
    Customer_service_calls: int


# ==========================================
# Home Endpoint
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Telecom Customer Churn Prediction API is Running"
    }


# ==========================================
# Prediction Endpoint
# ==========================================

@app.post("/predict")
def predict(customer: Customer):

    try:

        df = pd.DataFrame([{

            "State": customer.State,
            "Account length": customer.Account_length,
            "Area code": customer.Area_code,
            "International plan": customer.International_plan,
            "Voice mail plan": customer.Voice_mail_plan,
            "Number vmail messages": customer.Number_vmail_messages,
            "Total day minutes": customer.Total_day_minutes,
            "Total day calls": customer.Total_day_calls,
            "Total day charge": customer.Total_day_charge,
            "Total eve minutes": customer.Total_eve_minutes,
            "Total eve calls": customer.Total_eve_calls,
            "Total eve charge": customer.Total_eve_charge,
            "Total night minutes": customer.Total_night_minutes,
            "Total night calls": customer.Total_night_calls,
            "Total night charge": customer.Total_night_charge,
            "Total intl minutes": customer.Total_intl_minutes,
            "Total intl calls": customer.Total_intl_calls,
            "Total intl charge": customer.Total_intl_charge,
            "Customer service calls": customer.Customer_service_calls

        }])

        # Encode categorical columns
        df["State"] = state_encoder.transform(df["State"])

        df["International plan"] = intl_encoder.transform(
            df["International plan"]
        )

        df["Voice mail plan"] = voice_encoder.transform(
            df["Voice mail plan"]
        )

        # Prediction
        prediction = model.predict(df)[0]

        probability = model.predict_proba(df)[0]

        return {
            "Prediction": "Churn" if prediction == 1 else "No Churn",
            "Churn Probability": round(float(probability[1]) * 100, 2),
            "No Churn Probability": round(float(probability[0]) * 100, 2)
        }

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid input: {e}"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )