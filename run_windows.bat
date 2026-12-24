@echo off
setlocal
echo === Local AI Chatbot setup ===
if not exist .venv (
    python -m venv .venv
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Make sure Ollama is installed and running.
echo If needed, download the model with: ollama pull qwen3:0.6b
echo.
streamlit run app.py
pause
