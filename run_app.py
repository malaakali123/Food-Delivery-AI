import subprocess
import time
import sys
import os
import webbrowser

def run():
    print("Starting Food Delivery AI Intelligence Platform...")
    
    # 1. Start FastAPI Backend
    print("Starting Backend API on http://localhost:8000...")
    backend_process = subprocess.Popen(
        ["python", "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"],
        shell=True
    )
    
    # Wait for backend to initialize
    time.sleep(3)
    
    # 2. Start Next.js Frontend
    print("Starting Next.js Landing Page on http://localhost:3000...")
    nextjs_process = subprocess.Popen(
        ["npm", "run", "dev", "--prefix", "frontend"],
        shell=True
    )

    # 3. Start Streamlit Dashboard
    print("Starting Streamlit Dashboard on http://localhost:8501...")
    try:
        # Use --global.developmentMode=true or usageStats=false to prevent prompts
        dashboard_process = subprocess.Popen(
            ["python", "-m", "streamlit", "run", "dashboard.py", "--server.port", "8501", "--browser.gatherUsageStats", "false", "--server.headless", "true"],
            shell=True
        )
        print("\n" + "="*40)
        print("🚀 PLATFORM IS LIVE!")
        print("MAIN URL: http://localhost:3000")
        print("="*40)
        
        # Open browser automatically after a short delay
        print("\nOpening your browser to the Landing Page...")
        time.sleep(5) 
        webbrowser.open("http://localhost:3000")
        
        # Keep the script running
        backend_process.wait()
        nextjs_process.wait()
        dashboard_process.wait()
        
    except KeyboardInterrupt:
        print("\nShutting down platform...")
        backend_process.terminate()
        nextjs_process.terminate()
        dashboard_process.terminate()

if __name__ == "__main__":
    run()
