import pandas as pd
import numpy as np
import re
from textblob import TextBlob
import os

# Create paths
input_path = "datasets/raw/zomato.csv"
output_path = "datasets/cleaned/zomato_cleaned.csv"

print("Starting data preprocessing...")

# Load data
df = pd.read_csv(input_path, encoding='latin1')
print(f"Loaded {len(df)} rows.")

# 1. Data Cleaning
# Fix rate column (e.g., '4.1/5' -> 4.1)
def clean_rate(x):
    if isinstance(x, str):
        if '/5' in x:
            return float(x.split('/')[0])
        elif 'NEW' in x or '-' in x:
            return np.nan
    return x

df['rate'] = df['rate'].apply(clean_rate)
df['rate'] = df['rate'].fillna(df['rate'].median())

# Fix approx_cost (e.g., '1,200' -> 1200)
def clean_cost(x):
    if isinstance(x, str):
        return float(x.replace(',', ''))
    return x

df['approx_cost(for two people)'] = df['approx_cost(for two people)'].apply(clean_cost)
df['approx_cost(for two people)'] = df['approx_cost(for two people)'].fillna(df['approx_cost(for two people)'].median())

# Binary encoding
df['online_order'] = df['online_order'].map({'Yes': 1, 'No': 0})
df['book_table'] = df['book_table'].map({'Yes': 1, 'No': 0})

# 2. Feature Engineering
print("Performing feature engineering...")

# Sentiment Score (on a sample or subset to save time, or just skip if too slow - let's try basic)
def get_sentiment(text):
    # reviews_list is often "[('Rated 4.0', 'RATED\\n  ...'), ...]"
    # Extract only letters for speed
    try:
        clean_text = re.sub(r'[^a-zA-Z\s]', '', str(text))
        return TextBlob(clean_text).sentiment.polarity
    except:
        return 0.0

# Sampling for sentiment if data is too big
# For this project, we'll process it all but keep it simple
df['sentiment_score'] = df['reviews_list'].str.slice(0, 500).apply(get_sentiment)

# Review Count proxy
df['review_count'] = df['votes']

# Restaurant Score
# Scale votes to 0-1 and combine with rate
votes_min = df['votes'].min()
votes_max = df['votes'].max()
df['normalized_votes'] = (df['votes'] - votes_min) / (votes_max - votes_min)
df['restaurant_score'] = (df['rate'] * 0.7) + (df['normalized_votes'] * 3.0) 

# Demand Score (Proxy)
# High demand if high votes and high rate
df['demand_score'] = (df['votes'] * 0.6) + (df['rate'] * 100)
# Normalize demand score 0-100
d_min = df['demand_score'].min()
d_max = df['demand_score'].max()
df['demand_score'] = ((df['demand_score'] - d_min) / (d_max - d_min)) * 100

# Churn Label (Proxy)
# If rate is low and votes are low, likely to churn (1), else 0
df['churn_label'] = ((df['rate'] < 3.2) & (df['votes'] < 50)).astype(int)

# Estimated Delivery Time (Derived Rules)
# Base time 25 mins + cost factor + rate factor + random noise
np.random.seed(42)
df['estimated_delivery_time'] = (
    30 
    + (df['approx_cost(for two people)'] / 500) 
    - (df['rate'] * 2) 
    + np.random.randint(-5, 10, size=len(df))
).clip(15, 60)

# Price Category
df['price_category'] = pd.qcut(df['approx_cost(for two people)'], q=3, labels=['Budget', 'Moderate', 'Premium'])

# Clean text for NLP module (Fake review detection)
def clean_review_text(text):
    if not isinstance(text, str): return ""
    # Extract the actual review text from the list of tuples string
    # Simplified: just clean the whole string
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

df['cleaned_reviews'] = df['reviews_list'].str.slice(0, 1000).apply(clean_review_text)

# Save cleaned data
print(f"Saving cleaned data to {output_path}...")
df.to_csv(output_path, index=False)
print("Data preprocessing complete!")
