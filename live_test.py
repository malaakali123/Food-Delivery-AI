import requests
import json

BASE_URL = "http://localhost:8000"

def test_live_endpoint(endpoint, payload):
    print(f"\nTesting {endpoint}...")
    try:
        response = requests.post(f"{BASE_URL}{endpoint}", json=payload)
        print(f"Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")
    except Exception as e:
        print(f"Connection Error: {e}")

# 1. Demand
test_live_endpoint("/predict-demand", {
    "rate": 4.0,
    "votes": 500,
    "approx_cost": 800.0,
    "online_order": 1,
    "book_table": 1,
    "price_category_idx": 1,
    "city_idx": 5
})

# 2. Delivery
test_live_endpoint("/predict-delivery-time", {
    "approx_cost": 500.0,
    "rate": 4.2,
    "online_order": 1,
    "votes": 200,
    "price_category_idx": 1
})

# 3. Churn
test_live_endpoint("/predict-churn", {
    "rate": 4.0,
    "votes": 200,
    "approx_cost": 500.0,
    "restaurant_score": 5.5,
    "price_category_idx": 1
})
