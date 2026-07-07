# 📞 Telecom Churn Prediction with FastAPI & Streamlit

A production-ready machine learning application that predicts whether a telecom customer is likely to churn. The project exposes the trained model through a **FastAPI REST API** and provides an interactive **Streamlit web interface** for real-time predictions.

---

## 🚀 Project Overview

Customer churn is one of the biggest challenges in the telecommunications industry. This application uses a trained machine learning model to predict whether a customer is likely to leave the telecom service based on their account information and usage behavior.

The project demonstrates an end-to-end machine learning deployment workflow, including:

- Data preprocessing
- Machine learning model inference
- REST API development using FastAPI
- Interactive frontend using Streamlit
- Model serialization with Joblib/Pickle

---

## 🛠 Tech Stack

- Python
- FastAPI
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Uvicorn

---

## 📁 Project Structure

```
Telecom_churn_fastapi_streamlit/
│
├── app.py                      # FastAPI application
├── streamlit_app.py            # Streamlit frontend
├── requirements.txt
├── .gitignore
│
└── models/
    ├── telecom_churn_model.pkl
    ├── state_encoder.joblib
    ├── intl_encoder.joblib
    └── voice_encoder.joblib
```

---

## 📊 Features

- Predict customer churn in real time
- FastAPI REST API
- Interactive Streamlit dashboard
- Automatic categorical encoding
- Easy deployment
- Clean project structure

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/faithiskey/Telecom_churn_fastapi_streamlit.git
```

Move into the project folder

```bash
cd Telecom_churn_fastapi_streamlit
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the FastAPI Server

```bash
uvicorn app:app --reload
```

Open

```
http://127.0.0.1:8000
```

Interactive API documentation

```
http://127.0.0.1:8000/docs
```

---

## ▶️ Running the Streamlit App

```bash
streamlit run streamlit_app.py
```

The application will launch automatically in your browser.

---

## 📥 Example Input

```json
{
  "State": "NJ",
  "Account_length": 137,
  "Area_code": 415,
  "International_plan": "Yes",
  "Voice_mail_plan": "No",
  "Number_vmail_messages": 0,
  "Total_day_minutes": 243.4,
  "Total_day_calls": 114,
  "Total_day_charge": 41.38,
  "Total_eve_minutes": 121.2,
  "Total_eve_calls": 110,
  "Total_eve_charge": 10.30,
  "Total_night_minutes": 162.6,
  "Total_night_calls": 104,
  "Total_night_charge": 7.32,
  "Total_intl_minutes": 12.2,
  "Total_intl_calls": 3,
  "Total_intl_charge": 3.29,
  "Customer_service_calls": 1
}
```

---

## 📤 Example Response

```json
{
    "prediction": "No Churn"
}
```

---

## 🎯 Skills Demonstrated

- Machine Learning Deployment
- REST API Development
- Streamlit Dashboard Development
- Model Serialization
- Feature Encoding
- API Testing
- Python Development
- Software Engineering Best Practices



---

## 👩‍💻 Author

**Faith Onalu-Iwuchukwu**

- GitHub: https://github.com/faithiskey

---

## ⭐ If you found this project useful, please consider giving it a star!
