"""
Demo mode for Smilo - works without external AI dependencies
This provides a fallback when API keys or dependencies are not available
"""

import streamlit as st
import random
from datetime import datetime, timedelta
from typing import Dict, List

class DemoLLMManager:
    """Demo LLM manager that provides mock responses"""
    
    def __init__(self):
        self.name = "Demo LLM Manager"
    
    def chat_with_groq(self, messages: List[Dict], model: str = "llama3-8b-8192") -> str:
        """Mock Groq response"""
        user_message = messages[-1]["content"] if messages else "Hello"
        
        # Simple keyword-based responses
        if "task" in user_message.lower():
            return "I'd be happy to help you with task management! Here are some suggestions:\n\n1. Break large tasks into smaller, manageable steps\n2. Prioritize tasks by importance and urgency\n3. Set realistic deadlines\n4. Use time-blocking techniques\n5. Take regular breaks to maintain focus"
        
        elif "mood" in user_message.lower() or "feel" in user_message.lower():
            return "I understand you're sharing your feelings. Here are some ways to improve your emotional well-being:\n\n• Practice deep breathing exercises\n• Take a short walk in nature\n• Listen to calming music\n• Write down three things you're grateful for\n• Connect with a friend or loved one"
        
        elif "stress" in user_message.lower():
            return "Stress management is important for your well-being. Try these techniques:\n\n🧘 Practice mindfulness meditation\n🌿 Spend time in nature\n📝 Journal your thoughts and feelings\n💪 Engage in physical exercise\n🎵 Listen to relaxing music\n\nRemember, it's okay to take breaks and prioritize self-care."
        
        elif "productivity" in user_message.lower():
            return "Here are some productivity tips to help you stay focused:\n\n⏰ Use the Pomodoro Technique (25 min work, 5 min break)\n📋 Create a daily task list\n🎯 Focus on one task at a time\n📱 Minimize distractions\n💡 Take regular breaks to recharge"
        
        else:
            responses = [
                "That's an interesting point! I'm here to help you with productivity, emotional well-being, and task management. What specific area would you like to focus on?",
                "I understand. As your AI companion, I'm designed to help make your daily life easier and more joyful. How can I assist you today?",
                "Thank you for sharing that with me. I'm here to support you with various aspects of your life. What would you like to work on?",
                "I appreciate you taking the time to communicate with me. Let's work together to improve your day. What's on your mind?",
                "That's great! I'm excited to help you achieve your goals. What would you like to accomplish today?"
            ]
            return random.choice(responses)
    
    def chat_with_gemini(self, prompt: str) -> str:
        """Mock Gemini response"""
        return self.chat_with_groq([{"role": "user", "content": prompt}])
    
    def analyze_sentiment(self, text: str) -> Dict:
        """Mock sentiment analysis"""
        # Simple keyword-based sentiment analysis
        positive_words = ["happy", "great", "excited", "wonderful", "amazing", "good", "love", "enjoy", "fantastic", "excellent"]
        negative_words = ["sad", "angry", "frustrated", "stressed", "worried", "anxious", "tired", "bad", "hate", "terrible"]
        
        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            sentiment = "positive"
            emotion = "happy"
            stress_level = random.randint(1, 4)
        elif negative_count > positive_count:
            sentiment = "negative"
            emotion = "concerned"
            stress_level = random.randint(6, 9)
        else:
            sentiment = "neutral"
            emotion = "calm"
            stress_level = random.randint(4, 6)
        
        suggestions = {
            "positive": "Keep up the positive energy! Consider sharing your good mood with others.",
            "negative": "I understand you're going through a tough time. Consider taking a break and doing something you enjoy.",
            "neutral": "Take a moment to reflect on your day and consider what would make you feel better."
        }
        
        return {
            "sentiment": sentiment,
            "emotion": emotion,
            "stress_level": stress_level,
            "suggested_action": suggestions.get(sentiment, "Take time for self-care")
        }
    
    def generate_task_suggestions(self, context: str) -> List[str]:
        """Mock task suggestions"""
        suggestions = [
            "Review and organize your email inbox",
            "Take a 10-minute walk to refresh your mind",
            "Plan your meals for the next few days",
            "Call or text a friend or family member",
            "Update your calendar with upcoming events",
            "Do a quick 5-minute meditation",
            "Organize your workspace",
            "Read an article or book for 15 minutes",
            "Write down three things you're grateful for",
            "Do some light stretching or exercise"
        ]
        return random.sample(suggestions, min(5, len(suggestions)))
    
    def generate_mindfulness_response(self, user_input: str, emotion: str) -> str:
        """Mock mindfulness response"""
        responses = {
            "happy": "I'm so glad you're feeling happy! Your positive energy is wonderful. Consider sharing this joy with others or doing something creative to channel this positive feeling.",
            "sad": "I hear that you're feeling sad, and I want you to know that it's okay to feel this way. Sometimes we need to sit with our emotions. Consider doing something gentle and kind for yourself today.",
            "stressed": "I can sense that you're feeling stressed. Remember to breathe deeply and take things one step at a time. You don't have to handle everything at once.",
            "anxious": "Anxiety can be overwhelming, but you're not alone. Try the 4-7-8 breathing technique: inhale for 4, hold for 7, exhale for 8. This can help calm your nervous system.",
            "excited": "Your excitement is contagious! Channel this energy into something productive or creative. This is a great time to tackle challenging tasks.",
            "tired": "It sounds like you could use some rest. Listen to your body and give yourself permission to slow down. Even a short break can make a big difference.",
            "frustrated": "Frustration is a natural emotion when things don't go as planned. Take a step back, breathe, and remember that this feeling will pass. You're doing your best.",
            "calm": "I'm glad you're feeling calm. This is a perfect state for reflection and planning. Consider what you'd like to accomplish or how you can maintain this peaceful feeling."
        }
        
        return responses.get(emotion, "Thank you for sharing your feelings with me. I'm here to support you through whatever you're experiencing. Remember to be kind to yourself.")

# Global demo instance
demo_llm_manager = DemoLLMManager()
