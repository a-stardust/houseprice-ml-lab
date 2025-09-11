import streamlit as st
import joblib
import pandas as pd
localities = [
    'BTM Layout', 
    'Attibele', 
    'K R Puram', 
    'Marathahalli', 
    'Indiranagar', 
    'Electronic City', 
    'Yalahanka', 
    'Malleshwaram', 
    'Jayanagar'
]
st.title("🏠 House Price Predictor")

model = joblib.load("../model.pkl")

with st.form("predict"):
    rent = st.number_input("Monthly Rent", value=15000)
    area = st.number_input("area", value=1000)
    
    locality = st.selectbox("Select Locality", localities)
    bathrooms = st.number_input("Bedrooms", value=2, min_value=0, max_value=10, step=1)
    parking = st.text_input("Parking (Open/Covered/Missing)", "Open")
    facing = st.text_input("Facing (North/South/East/West/Missing)", "North")
    BHK = st.number_input("BHK", value=2, min_value=0, max_value=10, step=1)
    submitted = st.form_submit_button("Predict")


if submitted:
    X = pd.DataFrame([{
        "rent": rent,
        "locality": locality if locality else "Missing",
        "bathrooms": bathrooms,
        "parking": parking if parking else "Missing",
        "facing": facing if facing else "Missing",
        "BHK": BHK,
        "area": area
    }])
    pred = model.predict(X)[0]
    print(pred)
    st.success(f"Predicted Price: {pred:,.2f}")
