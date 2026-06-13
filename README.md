# Credit Card Fraud Detection

Simple Streamlit app for checking whether a transaction looks fraudulent using a trained machine learning model.

## What it does

- Accepts transaction inputs for `Time`, `V1` through `V28`, and `Amount`
- Loads the trained model from `fraud_model.pkl`
- Predicts whether a transaction is fraudulent or legitimate

## Requirements

- Python 3.10 or later
- The model file `fraud_model.pkl` in the project root

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the app

```bash
streamlit run app.py
```

## Notes

- This project keeps the original app flow and interface simple.
- The app expects the model file to match the feature order used in the input form.