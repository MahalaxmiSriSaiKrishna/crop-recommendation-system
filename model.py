import numpy as np
import joblib

model = joblib.load("crop_model.pkl")

def recommendation(N, P, K, temperature, humidity, ph, rainfall):
    
    features = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
    probs = model.predict_proba(features)[0]
    max_prob = np.max(probs)
    prediction = model.classes_[np.argmax(probs)]

    return prediction, max_prob, probs