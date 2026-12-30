# used-vehicle-price-predictor
AI-Based Used Car and Bike Price Prediction using Random Forest Regression

# AI-Based Used Vehicle Price Predictor 🚗🏍️

An AI-based machine learning project designed to predict the estimated resale prices of used cars and bikes in the Indian market using Random Forest Regression.

## 📌 Project Overview

This project explores machine learning techniques to estimate used vehicle prices based on various vehicle-related attributes.

It includes two prediction systems:
- Used Car Price Prediction
- Used Bike Price Prediction

The project combines machine learning models with a Flask-based web application to provide a simple interface for price prediction.

## 🛠️ Technologies Used

- Python
- Machine Learning
- Random Forest Regression
- Pandas
- Scikit-learn
- Flask
- HTML
- Jupyter Notebook

## 📂 Project Structure

```text
used-vehicle-price-predictor/
│
├── app21.py
├── index21.html
│
├── bike_prediction_rf.ipynb
├── car_prediction_rf.ipynb
│
├── bike_price_model.pkl
├── car_price_model.pkl
│
├── benz.jpg
├── ninja.jpg
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Machine Learning Approach

The project uses Random Forest Regression to estimate vehicle prices.

Separate prediction models are developed for cars and bikes using their respective vehicle-related features.

The Jupyter notebooks contain the model development and experimentation workflows.

## 💻 Application

The Flask application connects the trained machine learning models with a web interface.

Users can provide vehicle information through the application and receive an estimated price prediction.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/bhaveshkhaire21/used-vehicle-price-predictor.git
```

### 2. Navigate to the project directory

```bash
cd used-vehicle-price-predictor
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app21.py
```

Open the local Flask URL displayed in your terminal.

**Note:** The trained model files and any required application assets must be present in the project directory. Training notebooks may also require their corresponding datasets.

## 🎯 Project Objectives

- Explore practical applications of machine learning.
- Understand Random Forest Regression.
- Develop separate prediction models for cars and bikes.
- Integrate machine learning models into a Flask web application.
- Build an interactive vehicle price prediction system.

## 👨‍💻 Author

**Bhavesh Baban Khaire**

GitHub: https://github.com/YOUR-USERNAME

---

⭐ If you find this project interesting, feel free to explore the repository!
