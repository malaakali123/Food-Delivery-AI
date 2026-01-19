# 🍱 Food Delivery AI Intelligence Platform

A high-performance, enterprise-grade analytics platform inspired by Foodpanda. Use advanced Machine Learning to optimize restaurant operations and customer experience.

## 🚀 Features
- **📊 Admin Dashboard**: Real-time analytics on 50k+ restaurants.
- **📈 Demand Forecasting**: XGBoost model to predict order volume.
- **🛡️ Fraud Detection**: NLP-based fake review classifier.
- **🛡️ Churn Prediction**: Early warning system for delivery partners.
- **🏆 Intelligent Ranking**: Proprietary scoring engine for restaurant quality.

## 🛠️ Tech Stack
- **Backend**: FastAPI, Pandas, Scikit-Learn, XGBoost, Joblib
- **Frontend (Live)**: Streamlit (Premium Custom Theme)
- **Frontend (Source)**: Next.js 14, Tailwind CSS, Framer Motion
- **Data Engineering**: Python processing of 500MB+ Zomato dataset.

## 🏃 Quick Start

### 1. Run the Platform
The easiest way to start both the API and the Dashboard is using the provided `run_app.py` script:
```bash
python run_app.py
```

### 2. Manual Start
**Backend (FastAPI):**
```bash
uvicorn backend.main:app --reload
```
**Frontend (Streamlit):**
```bash
streamlit run dashboard.py
```

## 📁 Project Structure
- `/backend`: FastAPI server and ML model artifacts.
- `/datasets`: Raw and cleaned data.
- `/frontend`: Source code for Next.js 14 web app.
- `dashboard.py`: Live-running professional dashboard.
- `/backend/training`: Scripts used for preprocessing and model training.

## 🎓 Final Project Output
This project is fully functional, data-driven (no synthetic data), and ready for production or academic presentation.
