# 🚀 Smilo Installation Guide

Welcome to Smilo! Follow these simple steps to get your AI life companion up and running.

## 📋 Prerequisites

- **Python 3.8+** (Download from [python.org](https://python.org))
- **Internet connection** for downloading dependencies
- **Microphone** (optional, for voice features)
- **Speakers/Headphones** (optional, for audio output)

## 🛠️ Quick Installation

### Option 1: Easy Setup (Windows)
1. **Double-click** `run_smilo.bat`
2. The script will automatically:
   - Check Python installation
   - Install dependencies
   - Launch Smilo in your browser

### Option 2: Manual Setup (All Platforms)

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Launch Smilo**
   ```bash
   streamlit run app.py
   ```

3. **Open Browser**
   Visit `http://localhost:8501`

### Option 3: Python Launcher
```bash
python run_smilo.py
```

## 🔑 API Configuration (Optional)

For full AI functionality, get free API keys:

1. **Groq API** (for LLM conversations)
   - Visit: [console.groq.com](https://console.groq.com)
   - Create account and get free API key

2. **Gemini API** (for content generation)
   - Visit: [makersuite.google.com](https://makersuite.google.com)
   - Create account and get free API key

3. **Create .env file** in the project directory:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## 🎮 Demo Mode

No API keys? No problem! Smilo includes a demo mode:

1. Launch the application
2. Click **"Enter Demo Mode"** 
3. Explore all features with sample data

## 🔧 Troubleshooting

### Common Issues

**"Module not found" error:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Port already in use:**
```bash
streamlit run app.py --server.port 8502
```

**Audio issues (Windows):**
- Install PyAudio: `pip install pyaudio`
- If that fails: `pip install pipwin && pipwin install pyaudio`

**Audio issues (macOS):**
```bash
brew install portaudio
pip install pyaudio
```

**Audio issues (Linux):**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

### Performance Tips

1. **Close other browser tabs** for better performance
2. **Use Chrome or Firefox** for best experience
3. **Enable microphone permissions** for voice features
4. **Stable internet connection** for AI features

## 🎯 First Steps

1. **Complete Setup**: Enter your name and preferences
2. **Try Demo Mode**: Load sample data to explore features
3. **Add API Keys**: Enable full AI functionality
4. **Start Journaling**: Begin with the Emotional Support Agent
5. **Create Tasks**: Use the Personal Task Agent
6. **Explore Marketplace**: Rent specialized AI agents

## 📱 Features Overview

- **📅 Personal Task Agent**: Manage tasks and schedules
- **💝 Emotional Support Agent**: Journaling and mood tracking  
- **⚡ Action Agent**: Execute real-world microtasks
- **🏪 Agent Marketplace**: Rent specialized AI agents
- **🎤 Voice Integration**: Speak naturally with AI
- **📊 Analytics**: Track productivity and well-being

## 🆘 Need Help?

- **Check the README.md** for detailed documentation
- **Try Demo Mode** first to understand features
- **Check browser console** for technical errors
- **Restart the application** if something seems stuck

## 🎉 You're Ready!

Congratulations! You're all set to start your journey with Smilo. 

**Remember**: Smilo is designed to ease your life and spread smiles. Take your time exploring the features and let the AI agents help you build better daily habits!

---

*Made with ❤️ for the Internet of Agents Hackathon*
