import streamlit as st
import numpy as np
import joblib
from model import recommendation
import matplotlib.pyplot as plt

model = joblib.load("crop_model.pkl")

st.set_page_config(page_title="Crop Recommendation", layout="wide")

st.title("🌾 Crop Recommendation System")
st.write("Enter soil and environmental conditions:")

st.sidebar.header("🌱 Input Parameters")

N = st.sidebar.number_input("Nitrogen (N)", min_value=0.0, max_value=200.0, value=90.0,step=0.1)
P = st.sidebar.number_input("Phosphorus (P)", min_value=0.0, max_value=200.0, value=42.0,step=0.1)
K = st.sidebar.number_input("Potassium (K)", min_value=0.0, max_value=200.0, value=43.0,step=0.1)
temperature = st.sidebar.number_input("Temperature (°C)", min_value=0.0, max_value=50.0, value=25.0,step=0.1)
humidity = st.sidebar.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=60.0,step=0.1)
ph = st.sidebar.number_input("pH Value", min_value=0.0, max_value=14.0, value=6.5,step=0.1)
rainfall = st.sidebar.number_input("Rainfall (mm)", min_value=0.0, max_value=300.0, value=150.0,step=0.1)

predict_button = st.sidebar.button("Predict Crop")

if predict_button:
    prediction, confidence, probs = recommendation(N, P, K, temperature, humidity, ph, rainfall)
    st.success(f"Recommended Crop: {prediction}")
    st.info(f"Confidence: {round(confidence*100,2)}%")

    top_indices = np.argsort(probs)[-3:][::-1]
    top_crops = [model.classes_[i] for i in top_indices]
    top_probs = [probs[i]*100 for i in top_indices]


    fig, ax = plt.subplots()
    ax.bar(top_crops, top_probs)
    ax.set_ylabel("Probability (%)")
    ax.set_ylim(0, 100)

    st.pyplot(fig)


