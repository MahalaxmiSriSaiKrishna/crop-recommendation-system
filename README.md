# 🌾 Crop Recommendation System

A Machine Learning based web application that recommends the most suitable crop based on soil nutrients and environmental conditions.

Built using **Scikit-learn** and deployed with **Streamlit**.

---

## 🚀 Features

- Input soil parameters:
  - Nitrogen (N)
  - Phosphorus (P)
  - Potassium (K)
- Input environmental conditions:
  - Temperature
  - Humidity
  - pH value
  - Rainfall
- Predicts the best suitable crop
- Displays prediction confidence
- Shows Top 3 crop probabilities in a bar chart
- Interactive Streamlit UI with sidebar inputs

---

## 🛠️ Tech Stack

- Python
- Scikit-learn
- Streamlit
- NumPy
- Matplotlib
- Joblib

---

## 📂 Project Structure

```
crop-recommendation-system/
│
├── app.py               # Streamlit Web App
├── model.py             # Recommendation function
├── crop_model.pkl       # Trained ML Model
├── requirements.txt     # Dependencies
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/MahalaxmiSriSaiKrishna/crop-recommendation-system.git
cd crop-recommendation-system
```

### 2️⃣ Create virtual environment (optional but recommended)

```
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 4️⃣ Run the application

```
streamlit run app.py
```

App will open at:

```
http://localhost:8501
```

---

## 📊 Example Inputs

| Parameter     | Sample Value |
|--------------|--------------|
| Nitrogen     | 90           |
| Phosphorus   | 42           |
| Potassium    | 43           |
| Temperature  | 25°C         |
| Humidity     | 60%          |
| pH           | 6.5          |
| Rainfall     | 150 mm       |

---

## 🧠 How It Works

1. User enters soil and climate values.
2. Input data is passed to the trained ML model.
3. Model predicts:
   - Recommended crop
   - Confidence score
   - Probability distribution
4. Top 3 crop probabilities are displayed using a bar chart.

---

## 📈 Model Information

- Model Type: (Update this — e.g., Random Forest Classifier)
- Dataset: Crop Recommendation Dataset
- Features: N, P, K, Temperature, Humidity, pH, Rainfall
- Output: Crop Label

---

## 🌍 Deployment

You can deploy this app easily using:

- Streamlit Cloud
- Render
- Railway
- Heroku

---

## 🤝 Contributing

Contributions are welcome!

If you’d like to improve this project:

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Submit a Pull Request

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

Your Name  
GitHub: https://github.com/MahalaxmiSriSaiKrishna

---

⭐ If you like this project, consider giving it a star!
