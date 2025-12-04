@echo off
echo Starting HRMS Chatbot with LangGraph Studio...

REM Start FastAPI server in background
echo Starting FastAPI server...
start "FastAPI Server" cmd /k "uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

REM Wait a moment for server to start
timeout /t 3 /nobreak > nul

REM Start LangGraph Studio
echo Starting LangGraph Studio...
python start_studio.py

pause