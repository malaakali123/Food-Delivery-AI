import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import requests
import joblib
import os
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Food Delivery AI | Intelligence Platform",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Premium CSS for "Foodpanda-style" aesthetics
st.markdown("""
<style>
    .main {
        background-color: #0d0d0d;
        color: #e0e0e0;
    }
    .stApp {
        background-image: radial-gradient(circle at 2px 2px, #262626 1px, transparent 0);
        background-size: 40px 40px;
    }
    h1, h2, h3 {
        color: #ff2b4e !important;
        font-family: 'Inter', sans-serif;
        font-weight: 800;
    }
    .stMetric {
        background: rgba(40, 40, 40, 0.6);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #333;
        transition: all 0.3s ease;
    }
    .stMetric:hover {
        border-color: #ff2b4e;
        transform: translateY(-5px);
    }
    .card {
        background: rgba(30,30,30,0.8);
        padding: 25px;
        border-radius: 20px;
        border: 1px solid #444;
        margin-bottom: 20px;
    }
    .sidebar .sidebar-content {
        background-color: #1a1a1a;
    }
    .stButton>button {
        background-color: #ff2b4e;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 10px 24px;
        font-weight: 700;
        width: 100%;
    }
    .stButton>button:hover {
        background-color: #d82441;
        box-shadow: 0 4px 15px rgba(255, 43, 78, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# API Configuration
API_URL = "http://localhost:8000"

# Title & Sidebar
st.sidebar.title("🍱 Food Delivery AI")
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3448/3448609.png", width=100)
menu = st.sidebar.selectbox("Navigation", 
    ["Landing Page", "Admin Dashboard", "Order Demand Prediction", "Delivery Analytics", "Fake Review Detector", "Churn Prediction", "Restaurant Ranking"]
)

# Landing Page
if menu == "Landing Page":
    st.title("🚀 Food Delivery Intelligence Platform")
    st.subheader("Transforming Food Delivery with Advanced ML & Real-time Analytics")
    
    col1, col2 = st.columns(2)
    with col1:
        st.write("""
        ### Why Choose Our Platform?
        - **Precision Demand Forecasting**: Predict order spikes before they happen.
        - **Accurate Delivery Estimates**: proprietary algorithms using restaurant performance data.
        - **Trust Optimization**: Detect fake reviews and maintain high marketplace integrity.
        - **Churn Mitigation**: Identify at-risk restaurants and automate retention strategies.
        """)
        if st.button("Explore Admin Dashboard"):
            st.info("Navigate via the sidebar to start exploring.")
    with col2:
        # Simple graphic representation
        fig = go.Figure(go.Scatterpolar(
            r=[5, 4, 3, 5, 2],
            theta=['Speed', 'Accuracy', 'Loyalty', 'Demand', 'Cost'],
            fill='toself',
            marker=dict(color='#ff2b4e')
        ))
        fig.update_layout(polar=dict(radialaxis=dict(visible=False)), showlegend=False, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

# Admin Dashboard
elif menu == "Admin Dashboard":
    st.title("📊 Enterprise Analytics Dashboard")
    
    # Fetch real stats from Backend
    try:
        resp = requests.get(f"{API_URL}/dashboard-stats")
        stats = resp.json() if resp.status_code == 200 else {}
    except:
        stats = {}

    # Header metrics
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Restaurants", f"{stats.get('total_restaurants', 0):,}", "+2.5%")
    m2.metric("Avg Service Rating", f"{stats.get('avg_rating', 0)} / 5", "+0.2")
    m3.metric("Online Adoption", f"{stats.get('online_order_pct', 0)}%", "+12%")
    m4.metric("Market Coverage", f"{len(stats.get('top_cities', []))} Cities", "Active")
    
    # Charts
    st.markdown("---")
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown("### 📍 Location Density")
        # Load sample data for maps/charts
        df = pd.read_csv("datasets/cleaned/zomato_cleaned.csv", nrows=1000)
        fig_city = px.histogram(df, x="listed_in(city)", color_discrete_sequence=['#ff2b4e'])
        fig_city.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='white')
        st.plotly_chart(fig_city, use_container_width=True)
        
    with c2:
        st.markdown("### 💹 Price vs Rating Distribution")
        fig_scatter = px.scatter(df, x="approx_cost(for two people)", y="rate", color="online_order", color_discrete_sequence=['#ff2b4e', '#00d2ff'])
        fig_scatter.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='white')
        st.plotly_chart(fig_scatter, use_container_width=True)

# Order Demand Prediction
elif menu == "Order Demand Prediction":
    st.title("📈 Order Demand Prediction")
    st.markdown("Predict future order demand for specific restaurant profiles.")
    
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            rate = st.slider("Target Rating", 1.0, 5.0, 4.0)
            votes = st.number_input("Current Votes", 0, 20000, 500)
            cost = st.number_input("Approx Cost", 100, 5000, 800)
        with col2:
            online = st.selectbox("Online Order", [1, 0], format_func=lambda x: "Yes" if x==1 else "No")
            table = st.selectbox("Book Table", [1, 0], format_func=lambda x: "Yes" if x==1 else "No")
            city = st.number_input("City ID (0-29)", 0, 29, 5)
        
        if st.button("Calculate Demand Score"):
            try:
                payload = {
                    "rate": rate,
                    "votes": votes,
                    "approx_cost": cost,
                    "online_order": online,
                    "book_table": table,
                    "price_category_idx": 1,
                    "city_idx": city
                }
                response = requests.post(f"{API_URL}/predict-demand", json=payload)
                if response.status_code == 200:
                    score = response.json()["demand_score"]
                    st.metric("Predicted Demand Score", f"{score:.1f} / 100")
                    st.progress(min(max(score/100, 0.0), 1.0))
                else:
                    st.error("Backend Error: Could not get prediction.")
            except Exception as e:
                st.error(f"Connection Error: {e}")
        st.markdown('</div>', unsafe_allow_html=True)

# Delivery Analytics
elif menu == "Delivery Analytics":
    st.title("🚚 Smart Delivery Analytics")
    st.markdown("Optimize logistics and predict delivery times using AI.")
    
    with st.container():
        st.markdown('<div class="card">', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            cost = st.number_input("Order Cost (INR)", 50, 5000, 500)
            rate = st.slider("Restaurant Rating", 1.0, 5.0, 4.0)
            online = st.selectbox("Online Order", [1, 0], format_func=lambda x: "Yes" if x==1 else "No")
        with col2:
            votes = st.number_input("Restaurant Votes", 0, 10000, 200)
            price_cat = st.selectbox("Price Category", [0, 1, 2], format_func=lambda x: ["Budget", "Moderate", "Premium"][x])
        
        if st.button("Predict Delivery Time"):
            try:
                payload = {
                    "approx_cost": cost,
                    "rate": rate,
                    "online_order": online,
                    "votes": votes,
                    "price_category_idx": price_cat
                }
                response = requests.post(f"{API_URL}/predict-delivery-time", json=payload)
                if response.status_code == 200:
                    data = response.json()
                    time_est = data["estimated_delivery_time"]
                    st.success(f"### Estimated Delivery Time: {time_est:.0f} Minutes")
                    st.info("Optimization Tip: Orders with online status tend to be 5-10% faster.")
                else:
                    st.error("Backend Error: Could not get delivery estimate.")
            except Exception as e:
                st.error(f"Connection Error: {e}")
        st.markdown('</div>', unsafe_allow_html=True)

# Fake Review Detector
elif menu == "Fake Review Detector":
    st.title("🛡️ NLP Fraud Detection")
    st.markdown("Analyze customer feedback to identify potential spam or fraudulent reviews.")
    
    review_text = st.text_area("Enter Review Text", "The food was amazing best experience ever truly loved it!", height=150)
    
    if st.button("Analyze Authenticity"):
        if len(review_text) < 10:
            st.warning("Please enter a longer review for reliable analysis.")
        else:
            try:
                response = requests.post(f"{API_URL}/detect-fake-review", json={"text": review_text})
                if response.status_code == 200:
                    res = response.json()
                    st.markdown("### System Analysis")
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Spam Probability", f"{res['confidence']*100:.1f}%", res['label'])
                    with col2:
                        st.metric("Authenticity", f"{(1-res['confidence'])*100 if res['is_fake'] else res['confidence']*100:.1f}%", "High" if not res['is_fake'] else "Low")
                    
                    if res['is_fake']:
                        st.error(f"Analysis Complete: This review is likely **{res['label']}**.")
                    else:
                        st.success(f"Analysis Complete: This review is likely **{res['label']}**.")
                else:
                    st.error("API Error: Backend failed.")
            except Exception as e:
                st.error(f"Connection Error: {e}")

# Churn Prediction
elif menu == "Churn Prediction":
    st.title("📉 Churn Risk Analysis")
    st.markdown("Identify restaurants at risk of dropping off the platform.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.write("#### Restaurant Metrics")
        r_score = st.slider("Restaurant Score", 0.0, 10.0, 5.5)
        r_votes = st.number_input("Last 30 Days Votes", 0, 1000, 20)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col2:
        st.image("https://cdn-icons-png.flaticon.com/512/2103/2103633.png", width=150)
        if st.button("Analyze Churn Risk"):
            try:
                payload = {
                    "rate": 4.0, # Using default for missing inputs
                    "votes": r_votes,
                    "approx_cost": 500.0,
                    "restaurant_score": r_score,
                    "price_category_idx": 1
                }
                response = requests.post(f"{API_URL}/predict-churn", json=payload)
                if response.status_code == 200:
                    res = response.json()
                    st.error(f"Predicted Risk Level: {res['risk_level']}")
                    st.write(f"Churn Probability: {res['probability']*100:.1f}%")
                else:
                    st.error("API Error")
            except Exception as e:
                st.error(f"Connection Error: {e}")

# Restaurant Ranking
elif menu == "Restaurant Ranking":
    st.title("🏆 Intelligent Ranking")
    st.markdown("Top performing partners based on the proprietary Multi-Signal Scoring Engine.")
    
    try:
        resp = requests.get(f"{API_URL}/restaurant-ranking")
        if resp.status_code == 200:
            ranking_list = resp.json()
            df_ranks = pd.DataFrame(ranking_list)
            df_ranks.index = df_ranks.index + 1
            st.table(df_ranks)
        else:
            st.error("Could not fetch rankings.")
    except:
        st.error("Connection lost.")

# Footer
st.markdown("---")
st.markdown("© 2026 Food Delivery AI Platform | Built with Antigravity for Professional Excellence")
