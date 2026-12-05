# Diabetes Prediction Using Machine Learning

**Developed by:** Shaik Mubeena Sulthana

## About
A machine learning web app that predicts whether a patient is likely to have diabetes from 8 medical inputs. The model is Logistic Regression, and the interface is built with Streamlit.

## Objectives
- Preprocess and analyze diabetes patient data
- Build a machine learning model for diabetes prediction
- Evaluate the model with standard metrics
- Provide a simple interface for predictions from patient inputs

## Dataset
Pima Indians Diabetes Dataset (768 records, 8 features, 1 outcome column).

Features: Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age.

## Tech Stack
Python, Pandas, NumPy, Scikit-learn, Joblib, Streamlit

## Model Performance
- Accuracy: 75%
- Test samples: 154 (80/20 split, random_state=42)
- Confusion matrix: [[79, 20], [18, 37]]

## Project Files
- `app.py` - Streamlit web app
- `train.py` - trains the model and saves it
- `get_data.py` - loads the dataset and saves a raw copy
- `diabetes.csv` - dataset
- `diabetes_model.pkl`, `scaler.pkl` - trained model and scaler
- `requirements.txt` - required packages

## How to Run
```
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python train.py
streamlit run app.py
```
The app opens at http://localhost:8501

## Sample Inputs
- No Diabetes: Pregnancies 1, Glucose 85, BP 65, Skin 20, Insulin 50, BMI 22, DPF 0.20, Age 22
- Diabetes: Pregnancies 3, Glucose 180, BP 120, Skin 35, Insulin 120, BMI 38, DPF 0.90, Age 50
