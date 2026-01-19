import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from xgboost import XGBRegressor, XGBClassifier
from sklearn.metrics import mean_squared_error, accuracy_score
import os

# Paths
input_path = "datasets/cleaned/zomato_cleaned.csv"
model_dir = "backend/models/"
os.makedirs(model_dir, exist_ok=True)

print("Loading cleaned dataset...")
df = pd.read_csv(input_path)

# Ensure categorical columns are handled if used in models
df['price_category_idx'] = df['price_category'].astype('category').cat.codes
df['city_idx'] = df['listed_in(city)'].astype('category').cat.codes

# 1. Order Demand Prediction (XGBoost Regressor)
print("Training Demand Prediction Model...")
X_demand = df[['rate', 'votes', 'approx_cost(for two people)', 'online_order', 'book_table', 'price_category_idx', 'city_idx']]
y_demand = df['demand_score']
X_train, X_test, y_train, y_test = train_test_split(X_demand, y_demand, test_size=0.2, random_state=42)
demand_model = XGBRegressor(n_estimators=100, learning_rate=0.1)
demand_model.fit(X_train, y_train)
joblib.dump(demand_model, os.path.join(model_dir, "demand_model.pkl"))
print("Demand model saved.")

# 2. Delivery Time Prediction (Random Forest)
print("Training Delivery Time Prediction Model...")
X_delivery = df[['approx_cost(for two people)', 'rate', 'online_order', 'votes', 'price_category_idx']]
y_delivery = df['estimated_delivery_time']
X_train, X_test, y_train, y_test = train_test_split(X_delivery, y_delivery, test_size=0.2, random_state=42)
delivery_model = RandomForestRegressor(n_estimators=50, max_depth=10)
delivery_model.fit(X_train, y_train)
joblib.dump(delivery_model, os.path.join(model_dir, "delivery_model.pkl"))
print("Delivery model saved.")

# 3. Fake Review Detection (NLP - TF-IDF + Logistic Regression)
# Note: Since we don't have ground truth labels for 'fake', we'll simulate a proxy
# or use a very basic logic (short reviews with high/low extremes)
print("Training Fake Review Detection Model...")
# Simulating fake labels: 1 if length < 20 or extreme rating in short text
df['fake_review_proxy'] = ((df['cleaned_reviews'].str.len() < 50) | (df['cleaned_reviews'].str.contains('bad|worst|amazing|best') & (df['cleaned_reviews'].str.len() < 30))).astype(int)
X_text = df['cleaned_reviews'].fillna("")
y_text = df['fake_review_proxy']
tfidf = TfidfVectorizer(max_features=1000)
X_tfidf = tfidf.fit_transform(X_text)
X_train, X_test, y_train, y_test = train_test_split(X_tfidf, y_text, test_size=0.2, random_state=42)
fake_review_model = LogisticRegression()
fake_review_model.fit(X_train, y_train)
joblib.dump(fake_review_model, os.path.join(model_dir, "fake_review_model.pkl"))
joblib.dump(tfidf, os.path.join(model_dir, "tfidf_vectorizer.pkl"))
print("Fake review model and vectorizer saved.")

# 4. Customer/Restaurant Segmentation (K-Means)
print("Training Segmentation Model...")
features_seg = df[['rate', 'votes', 'approx_cost(for two people)', 'restaurant_score']]
kmeans = KMeans(n_clusters=4, random_state=42)
df['segment'] = kmeans.fit_predict(features_seg)
joblib.dump(kmeans, os.path.join(model_dir, "segmentation_model.pkl"))
print("Segmentation model saved.")

# 5. Churn Prediction (XGBoost Classifier)
print("Training Churn Prediction Model...")
X_churn = df[['rate', 'votes', 'approx_cost(for two people)', 'restaurant_score', 'price_category_idx']]
y_churn = df['churn_label']
X_train, X_test, y_train, y_test = train_test_split(X_churn, y_churn, test_size=0.2, random_state=42)
churn_model = XGBClassifier(n_estimators=100)
churn_model.fit(X_train, y_train)
joblib.dump(churn_model, os.path.join(model_dir, "churn_model.pkl"))
print("Churn model saved.")

print("All models trained and saved successfully!")
