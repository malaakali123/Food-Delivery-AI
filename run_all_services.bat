@echo off
echo Starting Food Delivery AI Intelligence Platform...

:: Start Backend (FastAPI)
start "Backend API" cmd /k "python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000"

:: Start Frontend (Next.js)
start "Frontend UI" cmd /k "cd frontend && npm run dev"

:: Start Dashboard (Streamlit)
start "Admin Dashboard" cmd /k "python -m streamlit run dashboard.py --server.port 8501"

echo.
echo ==========================================
echo Platform addresses:
echo Frontend (Main Page): http://localhost:3000
echo Backend API (Docs):    http://localhost:8000/docs
echo Admin Dashboard:      http://localhost:8501
echo ==========================================
pause
