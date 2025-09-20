@echo off
echo 🚀 Starting Smilo - Your AI Life Companion...
echo ==================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

REM Check if app.py exists
if not exist "app.py" (
    echo ❌ app.py not found. Please run this script from the Smilo directory.
    pause
    exit /b 1
)

REM Check if requirements.txt exists
if exist "requirements.txt" (
    echo 💡 Installing/updating dependencies...
    pip install -r requirements.txt --quiet
)

REM Check for .env file
if exist ".env" (
    echo ✅ Found .env file with API keys
) else (
    echo 💡 No .env file found. You can still use demo mode!
    echo    To enable full AI features, create a .env file with:
    echo    GROQ_API_KEY=your_key_here
    echo    GEMINI_API_KEY=your_key_here
)

echo ==================================================
echo 🌟 Launching Smilo...
echo 📱 Your browser should open automatically
echo 🔗 If not, visit: http://localhost:8501
echo 💡 Press Ctrl+C to stop the application
echo ==================================================

REM Launch Streamlit with custom theme
streamlit run app.py --theme.base light --theme.primaryColor "#667eea" --theme.backgroundColor "#ffffff" --theme.secondaryBackgroundColor "#f0f2f6"

echo.
echo 👋 Thanks for using Smilo! See you next time!
pause
