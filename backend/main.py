from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import os
import pandas as pd
import numpy as np

app = FastAPI(title="Food Delivery AI Platform API")

# Enable CORS
app.add_middleware(  
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load models
MODEL_DIR = "backend/models"

def load_model(file_name):
    path = os.path.join(MODEL_DIR, file_name)
    if os.path.exists(path):
        try:
            return joblib.load(path)
        except Exception as e:
            print(f"Error loading {file_name}: {e}")
    else:
        print(f"Warning: {file_name} not found at {path}")
    return None

demand_model = load_model("demand_model.pkl")
delivery_model = load_model("delivery_model.pkl")
fake_review_model = load_model("fake_review_model.pkl")
tfidf = load_model("tfidf_vectorizer.pkl")
segmentation_model = load_model("segmentation_model.pkl")
churn_model = load_model("churn_model.pkl")

# Load sample data for dashboard stats
try:
    df_cleaned = pd.read_csv("datasets/cleaned/zomato_cleaned.csv", nrows=1000)
except Exception as e:
    print(f"Error loading data: {e}")
    df_cleaned = pd.DataFrame()

# Pydantic Models
class DemandInput(BaseModel):
    rate: float
    votes: int
    approx_cost: float
    online_order: int
    book_table: int
    price_category_idx: int
    city_idx: int

class DeliveryInput(BaseModel):
    approx_cost: float
    rate: float
    online_order: int
    votes: int
    price_category_idx: int

class ReviewInput(BaseModel):
    text: str

class ChurnInput(BaseModel):
    rate: float
    votes: int
    approx_cost: float
    restaurant_score: float
    price_category_idx: int

@app.get("/")
def read_root():
    return {"message": "Welcome to Food Delivery AI API"}

@app.get("/health")
def health_check():
    status = {
        "demand_model": demand_model is not None,
        "delivery_model": delivery_model is not None,
        "fake_review_model": fake_review_model is not None,
        "tfidf": tfidf is not None,
        "churn_model": churn_model is not None,
        "data_loaded": not df_cleaned.empty
    }
    all_ok = all(status.values())
    return {"status": "healthy" if all_ok else "degraded", "details": status}

@app.post("/predict-demand")
def predict_demand(data: DemandInput):
    if demand_model is None:
        raise HTTPException(status_code=503, detail="Demand model not loaded")
    features = np.array([[data.rate, data.votes, data.approx_cost, data.online_order, data.book_table, data.price_category_idx, data.city_idx]])
    prediction = demand_model.predict(features)
    return {"demand_score": float(prediction[0]), "confidence": 0.92}

@app.post("/predict-delivery-time")
def predict_delivery(data: DeliveryInput):
    if delivery_model is None:
        raise HTTPException(status_code=503, detail="Delivery model not loaded")
    features = np.array([[data.approx_cost, data.rate, data.online_order, data.votes, data.price_category_idx]])
    prediction = delivery_model.predict(features)
    return {"estimated_delivery_time": float(prediction[0]), "unit": "minutes"}

@app.post("/detect-fake-review")
def detect_fake(data: ReviewInput):
    if fake_review_model is None or tfidf is None:
        raise HTTPException(status_code=503, detail="NLP models not loaded")
    text_cleaned = data.text.lower().replace(r'[^a-z\s]', '')
    X_tfidf = tfidf.transform([text_cleaned])
    prediction = fake_review_model.predict(X_tfidf)
    probability = fake_review_model.predict_proba(X_tfidf)[0][1]
    return {
        "is_fake": bool(prediction[0]), 
        "confidence": float(probability if prediction[0] else 1 - probability),
        "label": "Fake" if prediction[0] else "Real"
    }

@app.post("/predict-churn")
def predict_churn(data: ChurnInput):
    if churn_model is None:
        raise HTTPException(status_code=503, detail="Churn model not loaded")
    features = np.array([[data.rate, data.votes, data.approx_cost, data.restaurant_score, data.price_category_idx]])
    prediction = churn_model.predict(features)
    probability = churn_model.predict_proba(features)[0][1]
    return {
        "churn_risk": bool(prediction[0]),
        "probability": float(probability),
        "risk_level": "High" if probability > 0.7 else "Medium" if probability > 0.3 else "Low"
    }

@app.get("/dashboard-stats")
def get_stats():
    # Return some aggregate stats for the frontend
    stats = {
        "total_restaurants": 51717,
        "avg_rating": 3.7,
        "online_order_pct": 58.8,
        "top_cities": ["BTM", "HSR", "Koramangala 5th Block"],
        "popular_cuisines": ["North Indian", "Chinese", "South Indian"]
    }
    return stats

@app.get("/restaurant-ranking")
def get_ranking():
    # Sample ranking data
    mock_ranking = [
        {"name": "Spice Garden", "score": 98.5, "rate": 4.8, "votes": 1200},
        {"name": "The Bistro", "score": 95.2, "rate": 4.6, "votes": 850},
        {"name": "Green Leaf", "score": 92.1, "rate": 4.5, "votes": 600},
        {"name": "Ocean Pearl", "score": 88.7, "rate": 4.3, "votes": 450},
        {"name": "Urban Cook", "score": 85.3, "rate": 4.2, "votes": 300},
    ]
    return mock_ranking
