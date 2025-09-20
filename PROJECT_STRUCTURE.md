# 📁 Smilo Project Structure

This document outlines the complete structure of the Smilo AI Life Companion project.

```
smilo-ai-companion/
├── 🚀 app.py                          # Main Streamlit application
├── ⚙️ config.py                       # Configuration and constants
├── 📋 requirements.txt                # Python dependencies
├── 🎮 demo_data.py                    # Sample data for demonstrations
├── 📖 README.md                       # Project documentation
├── 🛠️ INSTALL.md                      # Installation guide
├── 📊 PROJECT_STRUCTURE.md            # This file
├── 🖥️ run_smilo.py                    # Cross-platform launcher script
├── 🪟 run_smilo.bat                   # Windows batch launcher
│
├── 🤖 agents/                         # AI Agent implementations
│   ├── 📅 personal_task_agent.py      # Task management & productivity
│   ├── 💝 emotional_support_agent.py  # Emotional well-being & journaling
│   ├── ⚡ action_agent.py             # Real-world microtask execution
│   └── 🏪 agent_marketplace.py        # Agent rental & marketplace
│
├── 🔧 utils/                          # Utility modules
│   ├── 🧠 llm_clients.py             # AI model integrations (Groq/Gemini)
│   └── 🎤 voice_utils.py             # Voice processing (TTS/STT)
│
└── 📁 Media/                          # Project assets
    ├── Generated image 2.png          # Cover image
    └── Smilo-Your-AI-Life-Companion-on-Solana.pdf  # Project documentation
```

## 📝 File Descriptions

### Core Application Files

- **`app.py`** - Main Streamlit application with navigation, dashboard, and agent coordination
- **`config.py`** - Central configuration including API settings and agent definitions
- **`requirements.txt`** - All Python dependencies with versions
- **`demo_data.py`** - Sample data loader for demonstrating app features

### AI Agents (`agents/`)

Each agent is a self-contained module with its own interface and functionality:

- **Personal Task Agent** - Task management, scheduling, reminders, productivity analytics
- **Emotional Support Agent** - Journaling, mood tracking, mindfulness, sentiment analysis
- **Action Agent** - Simulated real-world task execution with Solana microtransactions
- **Agent Marketplace** - Browse, rent, and interact with specialized AI agents

### Utilities (`utils/`)

- **LLM Clients** - Interfaces for Groq and Gemini AI models
- **Voice Utils** - Text-to-speech and speech-to-text functionality

### Documentation & Setup

- **README.md** - Comprehensive project documentation
- **INSTALL.md** - Step-by-step installation guide
- **run_smilo.py/bat** - Easy-to-use launcher scripts

## 🎯 Key Features by File

### `app.py` - Main Application
- 🏠 Dashboard with comprehensive overview
- 🧭 Navigation between different agents
- ⚙️ Settings and configuration management
- 📊 Cross-agent analytics and insights
- 🎨 Custom styling and responsive design

### Agent Files
- 🔄 **Interoperability**: Agents share context and trigger each other
- 💾 **State Management**: Persistent data across sessions
- 🎨 **Rich UI**: Interactive forms, charts, and visualizations
- 🤖 **AI Integration**: Smart suggestions and automated responses

### Utility Files
- 🔌 **Modular Design**: Easy to extend with new AI providers
- 🛡️ **Error Handling**: Graceful fallbacks and user feedback
- 🎤 **Voice Support**: Optional audio input/output capabilities

## 🔄 Data Flow

```
User Input → Agent Interface → AI Processing → State Update → UI Refresh
     ↑                                                           ↓
     ←←←←←←←← Cross-Agent Communication ←←←←←←←←←←←←←←←←←←←←←←←←←←←
```

## 🚀 Getting Started

1. **Installation**: Follow `INSTALL.md`
2. **First Run**: Use `run_smilo.py` or `run_smilo.bat`
3. **Demo Mode**: Try sample data to explore features
4. **API Setup**: Add keys for full AI functionality
5. **Customization**: Modify agents or add new features

## 🔧 Development Notes

- **Framework**: Streamlit for rapid web app development
- **AI Models**: Groq (Llama 3) + Gemini for diverse capabilities
- **Voice**: Open-source libraries for accessibility
- **Blockchain**: Solana integration (simulated for demo)
- **Architecture**: Modular agents with shared state management

---

*This structure supports the Internet of Agents vision through interoperable, specialized AI agents that work together to enhance human life.*
