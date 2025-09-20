"""
Demo data for Smilo - AI Life Companion
This file contains sample data to demonstrate the app's features
"""

from datetime import datetime, timedelta
import streamlit as st

def load_demo_data():
    """Load demo data into session state"""
    
    # Demo tasks
    demo_tasks = [
        {
            "id": 1,
            "title": "Complete hackathon project",
            "due_date": (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
            "priority": "High",
            "completed": False,
            "created_at": (datetime.now() - timedelta(hours=2)).strftime("%Y-%m-%d %H:%M")
        },
        {
            "id": 2,
            "title": "Review Solana documentation",
            "due_date": datetime.now().strftime("%Y-%m-%d"),
            "priority": "Medium",
            "completed": True,
            "created_at": (datetime.now() - timedelta(hours=4)).strftime("%Y-%m-%d %H:%M")
        },
        {
            "id": 3,
            "title": "Test voice integration features",
            "due_date": datetime.now().strftime("%Y-%m-%d"),
            "priority": "Medium",
            "completed": False,
            "created_at": (datetime.now() - timedelta(hours=1)).strftime("%Y-%m-%d %H:%M")
        },
        {
            "id": 4,
            "title": "Prepare presentation slides",
            "due_date": (datetime.now() + timedelta(days=2)).strftime("%Y-%m-%d"),
            "priority": "High",
            "completed": False,
            "created_at": (datetime.now() - timedelta(minutes=30)).strftime("%Y-%m-%d %H:%M")
        },
        {
            "id": 5,
            "title": "Buy groceries for the week",
            "due_date": (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
            "priority": "Low",
            "completed": True,
            "created_at": (datetime.now() - timedelta(hours=6)).strftime("%Y-%m-%d %H:%M")
        }
    ]
    
    # Demo journal entries
    demo_journal_entries = [
        {
            "id": 1,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": "09:15",
            "text": "Feeling excited about the hackathon! Working on Smilo has been such a rewarding experience. The AI agents are coming together nicely and I can see how this could really help people manage their daily lives better.",
            "mood_rating": 8,
            "stress_level": 4,
            "sentiment": "positive",
            "emotion": "excited",
            "ai_stress_level": 3,
            "suggested_action": "Channel this positive energy into productive work sessions",
            "entry_type": "text"
        },
        {
            "id": 2,
            "date": (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d"),
            "time": "14:30",
            "text": "Had a challenging morning trying to integrate the voice features. Sometimes technical problems can be frustrating, but I know persistence pays off. Taking a short break to clear my mind.",
            "mood_rating": 5,
            "stress_level": 7,
            "sentiment": "neutral",
            "emotion": "frustrated",
            "ai_stress_level": 6,
            "suggested_action": "Take a 10-minute walk or practice deep breathing",
            "entry_type": "text"
        },
        {
            "id": 3,
            "date": (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d"),
            "time": "20:45",
            "text": "Really proud of the progress made today! The emotional support agent is working beautifully and the mood tracking features are insightful. This project feels meaningful - helping people with their emotional well-being through AI.",
            "mood_rating": 9,
            "stress_level": 2,
            "sentiment": "positive",
            "emotion": "proud",
            "ai_stress_level": 2,
            "suggested_action": "Celebrate this achievement and plan tomorrow's goals",
            "entry_type": "text"
        }
    ]
    
    # Demo mood history
    demo_mood_history = [
        {
            "date": (datetime.now() - timedelta(days=6)).strftime("%Y-%m-%d"),
            "mood": 7,
            "stress": 5,
            "sentiment": "positive"
        },
        {
            "date": (datetime.now() - timedelta(days=5)).strftime("%Y-%m-%d"),
            "mood": 6,
            "stress": 6,
            "sentiment": "neutral"
        },
        {
            "date": (datetime.now() - timedelta(days=4)).strftime("%Y-%m-%d"),
            "mood": 8,
            "stress": 3,
            "sentiment": "positive"
        },
        {
            "date": (datetime.now() - timedelta(days=3)).strftime("%Y-%m-%d"),
            "mood": 5,
            "stress": 7,
            "sentiment": "negative"
        },
        {
            "date": (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d"),
            "mood": 9,
            "stress": 2,
            "sentiment": "positive"
        },
        {
            "date": (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d"),
            "mood": 5,
            "stress": 7,
            "sentiment": "neutral"
        },
        {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "mood": 8,
            "stress": 4,
            "sentiment": "positive"
        }
    ]
    
    # Demo action history
    demo_action_history = [
        {
            "id": "action_1",
            "action_name": "Order Coffee",
            "description": "Ordering your favorite coffee from nearby café",
            "cost": 0.02,
            "status": "completed",
            "priority": "normal",
            "timestamp": (datetime.now() - timedelta(hours=2)).strftime("%Y-%m-%d %H:%M:%S"),
            "estimated_completion": (datetime.now() - timedelta(hours=1, minutes=45)).strftime("%Y-%m-%d %H:%M:%S")
        },
        {
            "id": "action_2",
            "action_name": "Book Ride",
            "description": "Booking a ride to your destination",
            "cost": 0.03,
            "status": "completed",
            "priority": "normal",
            "timestamp": (datetime.now() - timedelta(hours=5)).strftime("%Y-%m-%d %H:%M:%S"),
            "estimated_completion": (datetime.now() - timedelta(hours=4, minutes=30)).strftime("%Y-%m-%d %H:%M:%S")
        },
        {
            "id": "action_3",
            "action_name": "Pay Bills",
            "description": "Paying your pending utility bills",
            "cost": 0.005,
            "status": "completed",
            "priority": "normal",
            "timestamp": (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S"),
            "estimated_completion": (datetime.now() - timedelta(days=1) + timedelta(minutes=5)).strftime("%Y-%m-%d %H:%M:%S")
        }
    ]
    
    # Demo rented agents
    demo_rented_agents = [
        {
            "rental_id": "rental_1",
            "name": "Finance Advisor",
            "icon": "💰",
            "description": "Personal finance management and investment advice",
            "price": 0.01,
            "rental_date": (datetime.now() - timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S"),
            "usage_count": 5,
            "is_custom": False
        },
        {
            "rental_id": "rental_2", 
            "name": "Study Companion",
            "icon": "📚",
            "description": "Learning assistance and study planning",
            "price": 0.008,
            "rental_date": (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S"),
            "usage_count": 2,
            "is_custom": False
        }
    ]
    
    # Demo agent interactions
    demo_agent_interactions = {
        "Finance Advisor_rental_1": [
            {
                "role": "user",
                "content": "Can you help me create a budget for a college student?"
            },
            {
                "role": "assistant", 
                "content": "Absolutely! As a college student, creating a budget is crucial for financial success. Let's break this down into key categories:\n\n**Income Sources:**\n- Part-time job earnings\n- Financial aid/scholarships\n- Family support\n- Side gigs (tutoring, freelance work)\n\n**Essential Expenses (50-60% of income):**\n- Tuition and fees\n- Textbooks and supplies\n- Housing (dorm/rent)\n- Meal plan/groceries\n- Transportation\n\n**Personal Expenses (20-30%):**\n- Entertainment\n- Clothing\n- Personal care\n- Phone bill\n\n**Savings (10-20%):**\n- Emergency fund\n- Future goals\n\n**Pro Tips:**\n1. Use the 50/30/20 rule as a starting point\n2. Track expenses with apps like Mint or YNAB\n3. Look for student discounts everywhere\n4. Consider buying used textbooks or renting\n5. Cook meals instead of eating out frequently\n\nWould you like me to help you create a specific budget based on your income and expenses?"
            }
        ],
        "Study Companion_rental_2": [
            {
                "role": "user",
                "content": "What's the best way to prepare for final exams?"
            },
            {
                "role": "assistant",
                "content": "Great question! Here's a comprehensive final exam preparation strategy:\n\n**📅 Time Management (2-3 weeks before):**\n- Create a study schedule for each subject\n- Break topics into manageable chunks\n- Prioritize subjects based on difficulty and exam dates\n\n**📚 Study Techniques:**\n1. **Active Recall**: Test yourself without looking at notes\n2. **Spaced Repetition**: Review material at increasing intervals\n3. **Practice Problems**: Do past exams and sample questions\n4. **Summarization**: Create concise study guides\n5. **Teaching Method**: Explain concepts to others\n\n**🧠 Memory Enhancement:**\n- Use mnemonics for complex information\n- Create mind maps for visual learning\n- Study in different locations\n- Take regular breaks (Pomodoro Technique)\n\n**💪 Physical & Mental Health:**\n- Get 7-8 hours of sleep\n- Exercise regularly to reduce stress\n- Eat brain-healthy foods\n- Practice meditation or deep breathing\n\n**📝 Exam Day Strategy:**\n- Read all questions first\n- Start with easier questions\n- Manage your time wisely\n- Review answers if time permits\n\nWhich subjects are you most concerned about? I can provide more specific strategies!"
            }
        ]
    }
    
    # Load demo data into session state
    st.session_state.tasks = demo_tasks
    st.session_state.journal_entries = demo_journal_entries
    st.session_state.mood_history = demo_mood_history
    st.session_state.action_history = demo_action_history
    st.session_state.rented_agents = demo_rented_agents
    st.session_state.agent_interactions = demo_agent_interactions
    
    # Set demo balances
    st.session_state.solana_balance = 8.5
    st.session_state.marketplace_balance = 4.2
    
    # Set demo user info
    st.session_state.user_name = "Demo User"
    st.session_state.demo_mode = True
    st.session_state.primary_goals = ["Productivity", "Emotional Well-being", "Learning"]
    
    return True

def is_demo_data_loaded():
    """Check if demo data is already loaded"""
    return (hasattr(st.session_state, 'demo_mode') and 
            st.session_state.demo_mode and 
            hasattr(st.session_state, 'tasks') and 
            len(st.session_state.tasks) > 0)
