import joblib
import os
import numpy as np

MODEL_DIR = "backend/models"
print("Starting intensive prediction test...")

try:
    # 1. Test Delivery Model
    print("\nTesting Delivery Model...")
    delivery_model = joblib.load(os.path.join(MODEL_DIR, "delivery_model.pkl"))
    # Input: approx_cost, rate, online_order, votes, price_category_idx
    test_input = np.array([[500.0, 4.0, 1, 200, 1]])
    pred = delivery_model.predict(test_input)
    print(f"SUCCESS: Delivery Prediction = {pred}")
except Exception as e:
    print(f"FAILED: Delivery Prediction Error: {e}")

try:
    # 2. Test Fake Review Model
    print("\nTesting Fake Review Model...")
    fake_review_model = joblib.load(os.path.join(MODEL_DIR, "fake_review_model.pkl"))
    tfidf = joblib.load(os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl"))
    text = "The food was amazing best experience ever truly loved it!"
    text_cleaned = text.lower().replace(r'[^a-z\s]', '')
    X_tfidf = tfidf.transform([text_cleaned])
    pred = fake_review_model.predict(X_tfidf)
    prob = fake_review_model.predict_proba(X_tfidf)
    print(f"SUCCESS: Fake Review Prediction = {pred}, Proba = {prob}")
except Exception as e:
    print(f"FAILED: Fake Review Prediction Error: {e}")

print("\nTest complete.")
