import joblib
import os
import numpy as np

MODEL_DIR = "backend/models"
models = [
    "demand_model.pkl",
    "delivery_model.pkl",
    "fake_review_model.pkl",
    "tfidf_vectorizer.pkl",
    "segmentation_model.pkl",
    "churn_model.pkl"
]

print("Starting model loading test...")

for model_file in models:
    path = os.path.join(MODEL_DIR, model_file)
    if not os.path.exists(path):
        print(f"FAILED: {model_file} does not exist at {path}")
        continue
    try:
        model = joblib.load(path)
        print(f"SUCCESS: Loaded {model_file}")
        
        # Test basic prediction for demand_model
        if model_file == "demand_model.pkl":
            test_input = np.array([[4.0, 500, 800.0, 1, 1, 1, 5]])
            pred = model.predict(test_input)
            print(f"  Test Prediction (Demand): {pred}")
            
    except Exception as e:
        print(f"ERROR loading {model_file}: {e}")

print("Test complete.")
