# 📱 Smartphone Price Category Prediction

A Machine Learning web application that predicts the price category of a smartphone based on its specifications such as RAM, battery capacity, storage, display resolution, processor details, and connectivity features.

## 🚀 Live Demo

Add your Streamlit deployment link here:

```text
https://kartik-mobile-price-range-classifier.streamlit.app/
```

---

## 📌 Project Overview

This project uses a Logistic Regression model to classify smartphones into one of four price categories:

* 💰 Budget Smartphone
* 📱 Mid-Range Smartphone
* 🔥 Premium Smartphone
* 👑 Flagship Smartphone

The model was trained on smartphone specification data and deployed using Streamlit for real-time predictions.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* Matplotlib
* Seaborn

---

## 📊 Machine Learning Workflow

1. Data Cleaning & Preprocessing
2. Exploratory Data Analysis (EDA)
3. Feature Scaling using StandardScaler
4. Model Training
5. Model Evaluation
6. Model Deployment using Streamlit

---

## 🤖 Models Evaluated

| Model               | Accuracy |
| ------------------- | -------- |
| Logistic Regression | 96.5%    |
| SVM                 | 89.5%    |
| Random Forest       | 88.0%    |
| Decision Tree       | 83.0%    |
| KNN                 | 50.7%    |

### Best Performing Model

**Logistic Regression**

* Accuracy: 96.5%
* Used for final deployment

---

## 🎯 Features

* Interactive Streamlit Interface
* Real-Time Predictions
* Smartphone Category Classification
* Confidence Score Display
* Standardized Input Processing
* Responsive User Experience

---

## 📂 Project Structure

```text
mobile-price-range-prediction/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── requirements.txt
├── cellphone_price_pred.ipynb
├── datasets_11167_15520_train.csv
└── README.md
```

---

## 🧪 Example Prediction

### Input

* RAM: 4 GB
* Storage: 128 GB
* Battery: 5000 mAh
* Rear Camera: 50 MP
* Front Camera: 16 MP

### Output

👑 Flagship Smartphone

---

## 📈 Future Improvements

* Add feature importance visualization
* Compare multiple ML models in the app
* Improve UI/UX
* Deploy additional classification models
* Add smartphone recommendation features

---

## 👨‍💻 Author

**Kartik Jadhav**

GitHub: https://github.com/kartik0830
