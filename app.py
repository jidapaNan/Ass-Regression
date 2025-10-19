import streamlit as st
import pandas as pd
import pickle

# Load trained model
with open("model-reg-67130700305.pkl", "rb") as f:
    model = pickle.load(f)

st.title("📈 Sales Prediction App")

# User inputs
youtube = st.number_input("YouTube Ad Budget ($)", min_value=0.0)
tiktok = st.number_input("TikTok Ad Budget ($)", min_value=0.0)
instagram = st.number_input("Instagram Ad Budget ($)", min_value=0.0)

# When user clicks Predict
if st.button("Predict Sales"):
    new_data = pd.DataFrame({
        "youtube": [youtube],
        "tiktok": [tiktok],
        "instagram": [instagram]
    })
    prediction = model.predict(new_data)[0]
    st.success(f"Estimated Sales: {prediction:.2f}")
