import sys
import os
import traceback
import numpy as np
import pandas as pd

# Mocking FastAPI to avoid port/network issues
print("--- DEEP INTROSPECTION START ---")

try:
    import xgboost
    print(f"XGBoost Version: {xgboost.__version__}")
except ImportError:
    print("CRITICAL: xgboost is NOT installed in this environment.")

try:
    import sklearn
    print(f"Scikit-learn Version: {sklearn.__version__}")
except:
    pass

sys.path.append(os.getcwd())

from backend.main import demand_model, delivery_model, fake_review_model, tfidf, churn_model

def check_loaded(name, obj):
    if obj is None:
        print(f"ERROR: {name} failed to load.")
        return False
    else:
        print(f"SUCCESS: {name} is loaded ({type(obj)})")
        return True

models = {
    "demand_model": demand_model,
    "delivery_model": delivery_model,
    "fake_review_model": fake_review_model,
    "tfidf": tfidf,
    "churn_model": churn_model
}

loaded_status = {}
for name, obj in models.items():
    loaded_status[name] = check_loaded(name, obj)

print("\n--- Testing Inference Pipeline Logic ---")

# 1. Demand
if loaded_status["demand_model"]:
    try:
        features = np.array([[4.0, 500, 800.0, 1, 1, 1, 5]])
        pred = demand_model.predict(features)
        print(f"Demand Prediction Test: SUCCESS ({pred})")
    except Exception as e:
        print(f"Demand Prediction Test: FAILED")
        traceback.print_exc()

# 2. Delivery
if loaded_status["delivery_model"]:
    try:
        features = np.array([[500.0, 4.0, 1, 200, 1]])
        pred = delivery_model.predict(features)
        print(f"Delivery Prediction Test: SUCCESS ({pred})")
    except Exception as e:
        print(f"Delivery Prediction Test: FAILED")
        traceback.print_exc()

# 3. Fake Review
if loaded_status["fake_review_model"] and loaded_status["tfidf"]:
    try:
        text = "Amazing food!"
        text_cleaned = text.lower().replace(r'[^a-z\s]', '')
        X_tfidf = tfidf.transform([text_cleaned])
        pred = fake_review_model.predict(X_tfidf)
        print(f"Fake Review Test: SUCCESS ({pred})")
    except Exception as e:
        print(f"Fake Review Test: FAILED")
        traceback.print_exc()

# 4. Churn
if loaded_status["churn_model"]:
    try:
        features = np.array([[4.0, 500, 500.0, 5.5, 1]])
        pred = churn_model.predict(features)
        print(f"Churn Prediction Test: SUCCESS ({pred})")
    except Exception as e:
        print(f"Churn Prediction Test: FAILED")
        traceback.print_exc()

print("\n--- DEEP INTROSPECTION COMPLETED ---")
