# 😊 Smilo - Your AI Life Companion on Solana

**Tagline:** *Easing life, spreading smiles with AI-powered agents.*

Smilo is a next-generation AI life assistant built on Solana and Coral Protocol that combines productivity, emotional well-being, and real-world actions into seamless agent-powered experiences. Transform your daily routines into joyful experiences while saving time and reducing stress.

## 🌟 Features

### 🤖 Core AI Agents

1. **📅 Personal Task Agent**
   - Organize schedules and manage tasks
   - Smart reminders and notifications
   - Productivity analytics and insights
   - AI-powered task suggestions

2. **💝 Emotional Support Agent**
   - Daily journaling with sentiment analysis
   - Mood tracking and insights
   - Mindfulness exercises and techniques
   - Voice journaling support
   - Empathetic AI conversations

3. **⚡ Action Agent**
   - Execute real-world microtasks
   - Solana-powered micro-transactions
   - Smart action suggestions based on mood/context
   - Emergency and urgent actions

4. **🏪 Agent Marketplace**
   - Rent specialized AI agents (Finance Advisor, Health Buddy, etc.)
   - Pay-per-use model with Solana
   - Custom agent creation
   - Agent interaction tracking

### 🎯 Key Capabilities

- **Mood-to-Action Flow**: Emotional agent detects stress → triggers task reorganization → suggests uplifting actions
- **Voice Integration**: Natural voice input/output using open-source TTS/STT
- **Cross-Agent Intelligence**: Agents share context for better recommendations
- **Blockchain Integration**: Solana microtransactions for agent rentals and services
- **Personalized Dashboard**: Comprehensive overview of your digital life

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Streamlit
- API Keys (optional but recommended):
  - [Groq API Key](https://console.groq.com) (free)
  - [Gemini API Key](https://makersuite.google.com) (free)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ahsan3219/smilo-ai-companion.git
   cd smilo-ai-companion
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables (optional)**
   ```bash
   # Create a .env file
   GROQ_API_KEY=your_groq_api_key_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501` and start your Smilo journey!

### 🚀 Quick Start (Alternative Methods)

**Option 1: Easy Launcher**
```bash
python run_smilo.py
```

**Option 2: Windows Batch File**
```bash
run_smilo.bat
```

**Option 3: Test First**
```bash
python test_app.py  # Verify everything works
streamlit run app.py
```

## 🎮 Demo Mode

Don't have API keys? No problem! Smilo includes a demo mode with limited AI functionality so you can explore the interface and features.

## 📱 How to Use

### First Time Setup
1. Enter your name and preferences
2. Optionally add API keys for full AI functionality
3. Set your primary goals and daily routine

### Daily Workflow
1. **Morning**: Check dashboard for task overview and mood check-in
2. **Throughout the day**: Use voice journaling, add tasks, execute actions
3. **Evening**: Review productivity analytics and plan for tomorrow

### Example Use Case
> *A busy student wakes up stressed. The Emotional Agent detects anxiety in their journal entry. It triggers the Task Agent to reorganize today's tasks. Then it calls the Action Agent to book a tutoring session + order a coffee delivery. Result: The student feels lighter, supported, and ready for the day—smiles guaranteed.*

## 🛠️ Technical Architecture

### Built With
- **Frontend**: Streamlit with custom CSS styling
- **AI/ML**: Groq (Llama 3) + Gemini for reasoning and conversation
- **Voice**: SpeechRecognition + gTTS/pyttsx3 for TTS/STT
- **Blockchain**: Solana integration (simulated for demo)
- **Protocol**: Coral Protocol for agent interoperability

### Project Structure
```
smilo-ai-companion/
├── app.py                 # Main Streamlit application
├── config.py              # Configuration and constants
├── requirements.txt       # Python dependencies
├── utils/
│   ├── llm_clients.py    # AI model integrations
│   └── voice_utils.py    # Voice processing utilities
├── agents/
│   ├── personal_task_agent.py      # Task management
│   ├── emotional_support_agent.py  # Emotional well-being
│   ├── action_agent.py             # Real-world actions
│   └── agent_marketplace.py        # Agent rental system
└── README.md
```

## 🌐 Internet of Agents

Smilo demonstrates the power of the Internet of Agents through:

- **Agent Interoperability**: Agents share context and trigger each other
- **Coral Protocol Integration**: Seamless agent communication
- **Marketplace Economy**: Rent and create specialized agents
- **Cross-Domain Intelligence**: Emotional state influences productivity and actions

## 🎯 Use Cases

### For Individuals
- **Students**: Task management + stress relief + study planning
- **Professionals**: Productivity optimization + work-life balance
- **Anyone**: Daily emotional well-being + life automation

### For Developers
- **Agent Creation**: Build and monetize specialized AI agents
- **Revenue Stream**: Earn SOL from agent usage
- **Innovation**: Contribute to the Internet of Agents ecosystem

## 🔮 Future Roadmap

- [ ] Real Solana blockchain integration
- [ ] Mobile app development
- [ ] Advanced agent types (Travel, Finance, Health)
- [ ] Multi-language support
- [ ] Integration with external services (Google Calendar, Slack, etc.)
- [ ] Advanced analytics and insights
- [ ] Community agent sharing

## 🤝 Contributing

We welcome contributions! Whether it's:
- New agent types
- UI/UX improvements
- Bug fixes
- Documentation
- Feature suggestions

Please feel free to open issues and submit pull requests.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Coral Protocol** for enabling agent interoperability
- **Solana** for fast, low-cost transactions
- **Groq** and **Google** for AI model access
- **Streamlit** for the amazing web framework
- **Open Source Community** for TTS/STT libraries

## 🔧 Troubleshooting

### Common Issues

**Import Errors:**
```bash
# If you get import errors, try:
pip install --upgrade pip
pip install -r requirements.txt
```

**Google Generative AI Issues:**
- The app works without Gemini AI
- Demo mode provides full functionality
- Only Groq API is required for AI features

**Voice Features Not Working:**
- Voice features are optional
- Install additional packages if needed:
```bash
pip install speechrecognition pyttsx3 gtts pygame pyaudio
```

**Port Already in Use:**
```bash
streamlit run app.py --server.port 8502
```

### Test Your Installation
```bash
python test_app.py
```

## 📞 Support

Having issues? Need help?
- Check the [Issues](../../issues) page
- Run `python test_app.py` to diagnose problems
- Join our community discussions
- Contact the development team

---

**Made with ❤️ for the Internet of Agents Hackathon**

*Smilo: Where AI meets empathy, productivity meets joy, and technology serves humanity.*
