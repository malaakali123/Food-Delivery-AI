from fastapi.testclient import TestClient
import sys
import os

# Ensure root is in path
sys.path.append(os.getcwd())

from backend.main import app

client = TestClient(app)

print("--- DIAGNOSTIC START ---")

def test_endpoint(endpoint, payload):
    print(f"\nTesting {endpoint}...")
    try:
        response = client.post(endpoint, json=payload)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Success: {response.json()}")
        else:
            print(f"FAILED: {response.text}")
    except Exception as e:
        print(f"CRITICAL ERROR: {e}")

# 1. Demand Prediction
test_endpoint("/predict-demand", {
    "rate": 4.0,
    "votes": 500,
    "approx_cost": 800.0,
    "online_order": 1,
    "book_table": 1,
    "price_category_idx": 1,
    "city_idx": 5
})

# 2. Delivery Time
test_endpoint("/predict-delivery-time", {
    "approx_cost": 500.0,
    "rate": 4.2,
    "online_order": 1,
    "votes": 200,
    "price_category_idx": 1
})

# 3. Fake Review
test_endpoint("/detect-fake-review", {
    "text": "The food was amazing best experience ever truly loved it!"
})

# 4. Churn
test_endpoint("/predict-churn", {
    "rate": 4.0,
    "votes": 200,
    "approx_cost": 500.0,
    "restaurant_score": 5.5,
    "price_category_idx": 1
})

print("\n--- DIAGNOSTIC COMPLETED ---")
