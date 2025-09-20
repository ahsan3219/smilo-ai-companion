import streamlit as st
from groq import Groq
from config import GROQ_API_KEY, GEMINI_API_KEY
import json
from typing import Dict, List, Optional

# Import Gemini with error handling
try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    # Gemini not available - app will work with Groq only
    genai = None
    GEMINI_AVAILABLE = False

class LLMManager:
    """Manages interactions with Groq and Gemini AI models"""
    
    def __init__(self):
        self.groq_client = None
        self.gemini_model = None
        self._initialize_clients()
    
    def _initialize_clients(self):
        """Initialize AI clients with API keys"""
        try:
            if GROQ_API_KEY:
                self.groq_client = Groq(api_key=GROQ_API_KEY)
            
            if GEMINI_API_KEY and GEMINI_AVAILABLE and genai:
                genai.configure(api_key=GEMINI_API_KEY)
                self.gemini_model = genai.GenerativeModel('gemini-pro')
        except Exception as e:
            st.error(f"Error initializing AI clients: {e}")
    
    def chat_with_groq(self, messages: List[Dict], model: str = "llama3-8b-8192") -> str:
        """Send chat completion request to Groq"""
        try:
            if not self.groq_client:
                return "Groq client not initialized. Please check your API key."
            
            response = self.groq_client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.7,
                max_tokens=1024
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error with Groq: {str(e)}"
    
    def chat_with_gemini(self, prompt: str) -> str:
        """Send prompt to Gemini"""
        try:
            if not GEMINI_AVAILABLE or not genai:
                return "Gemini AI is not available. Please check your installation."
            
            if not self.gemini_model:
                return "Gemini client not initialized. Please check your API key."
            
            response = self.gemini_model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error with Gemini: {str(e)}"
    
    def analyze_sentiment(self, text: str) -> Dict:
        """Analyze sentiment using Groq"""
        prompt = f"""
        Analyze the sentiment and emotional state of the following text and return a JSON response:
        
        Text: "{text}"
        
        Return JSON with:
        - sentiment: positive/negative/neutral
        - emotion: primary emotion detected
        - stress_level: 1-10 scale
        - suggested_action: brief suggestion for improvement
        
        JSON:
        """
        
        messages = [{"role": "user", "content": prompt}]
        response = self.chat_with_groq(messages)
        
        try:
            # Extract JSON from response
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            if json_start != -1 and json_end != -1:
                json_str = response[json_start:json_end]
                return json.loads(json_str)
        except:
            pass
        
        # Fallback response
        return {
            "sentiment": "neutral",
            "emotion": "calm",
            "stress_level": 5,
            "suggested_action": "Take a moment to breathe and reflect"
        }
    
    def generate_task_suggestions(self, context: str) -> List[str]:
        """Generate task suggestions using Gemini"""
        prompt = f"""
        Based on the following context, suggest 3-5 actionable tasks that would help improve the person's day:
        
        Context: {context}
        
        Return only a simple list of tasks, one per line, without numbers or bullets.
        """
        
        response = self.chat_with_gemini(prompt)
        tasks = [task.strip() for task in response.split('\n') if task.strip()]
        return tasks[:5]  # Limit to 5 tasks
    
    def generate_mindfulness_response(self, user_input: str, emotion: str) -> str:
        """Generate empathetic mindfulness response"""
        prompt = f"""
        You are Smilo's Emotional Support Agent. The user is feeling {emotion} and has shared:
        "{user_input}"
        
        Respond with warmth, empathy, and practical mindfulness advice. Keep it conversational and supportive.
        Include a brief mindfulness exercise or positive affirmation if appropriate.
        """
        
        messages = [{"role": "user", "content": prompt}]
        return self.chat_with_groq(messages)

# Global instance
llm_manager = LLMManager()
