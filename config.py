import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# Solana Configuration (for future integration)
SOLANA_RPC_URL = os.getenv("SOLANA_RPC_URL", "https://api.devnet.solana.com")

# App Configuration
APP_TITLE = "Smilo - Your AI Life Companion"
APP_ICON = "😊"
TAGLINE = "Easing life, spreading smiles with AI-powered agents"

# Agent Configuration
AGENTS = {
    "personal_task": {
        "name": "Personal Task Agent",
        "icon": "📅",
        "description": "Organizes schedules, automates reminders, and coordinates across tools"
    },
    "emotional_support": {
        "name": "Emotional Support Agent", 
        "icon": "💝",
        "description": "Acts as a journaling + mindfulness coach with empathetic conversations"
    },
    "action_agent": {
        "name": "Action Agent",
        "icon": "⚡",
        "description": "Executes real-world microtasks like ordering food, booking travel, paying bills"
    }
}

# Marketplace Agents
MARKETPLACE_AGENTS = [
    {"name": "Finance Advisor", "icon": "💰", "price": 0.01, "description": "Personal finance management and investment advice"},
    {"name": "Health Buddy", "icon": "🏃", "price": 0.005, "description": "Fitness tracking and wellness coaching"},
    {"name": "Event Planner", "icon": "🎉", "price": 0.02, "description": "Plan and organize events and celebrations"},
    {"name": "Travel Guide", "icon": "✈️", "price": 0.015, "description": "Travel planning and destination recommendations"},
    {"name": "Study Companion", "icon": "📚", "price": 0.008, "description": "Learning assistance and study planning"},
    {"name": "Meal Planner", "icon": "🍽️", "price": 0.006, "description": "Nutrition planning and recipe suggestions"}
]
