import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from streamlit_option_menu import option_menu
from typing import Dict, List

# Import configuration and agents
from config import APP_TITLE, APP_ICON, TAGLINE, AGENTS
from agents.personal_task_agent import PersonalTaskAgent
from agents.emotional_support_agent import EmotionalSupportAgent
from agents.action_agent import ActionAgent
from agents.agent_marketplace import AgentMarketplace
from demo_data import load_demo_data, is_demo_data_loaded
from demo_mode import demo_llm_manager

# Try to import real utilities, fall back to demo mode if not available
try:
    from utils.llm_clients import llm_manager
    from utils.voice_utils import voice_manager
    REAL_UTILITIES_AVAILABLE = True
except ImportError as e:
    st.warning(f"Some utilities not available, using demo mode: {e}")
    llm_manager = demo_llm_manager
    voice_manager = None
    REAL_UTILITIES_AVAILABLE = False

# Page configuration
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .agent-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        text-align: center;
        margin: 0.5rem;
    }
    
    .success-message {
        background: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    .stButton > button {
        width: 100%;
        border-radius: 20px;
        border: none;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

class SmiloApp:
    """Main Smilo application class"""
    
    def __init__(self):
        self.personal_task_agent = PersonalTaskAgent()
        self.emotional_support_agent = EmotionalSupportAgent()
        self.action_agent = ActionAgent()
        self.agent_marketplace = AgentMarketplace()
        
        # Initialize session state
        if 'current_page' not in st.session_state:
            st.session_state.current_page = "Dashboard"
        if 'user_name' not in st.session_state:
            st.session_state.user_name = "Friend"
        if 'setup_complete' not in st.session_state:
            st.session_state.setup_complete = False
    
    def run(self):
        """Run the main application"""
        
        # Check if setup is complete
        if not st.session_state.setup_complete:
            self._render_setup()
            return
        
        # Main app layout
        self._render_header()
        self._render_navigation()
        
        # Route to selected page
        if st.session_state.current_page == "Dashboard":
            self._render_dashboard()
        elif st.session_state.current_page == "Personal Task Agent":
            self.personal_task_agent.render_interface()
        elif st.session_state.current_page == "Emotional Support Agent":
            self.emotional_support_agent.render_interface()
        elif st.session_state.current_page == "Action Agent":
            self.action_agent.render_interface()
        elif st.session_state.current_page == "Agent Marketplace":
            self.agent_marketplace.render_interface()
        elif st.session_state.current_page == "Settings":
            self._render_settings()
    
    def _render_setup(self):
        """Render initial setup screen"""
        st.markdown(f"""
        <div class="main-header">
            <h1>{APP_ICON} {APP_TITLE}</h1>
            <p style="font-size: 1.2em; margin: 0;">{TAGLINE}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("## Welcome to Smilo! 🎉")
        st.write("Let's get you set up with your AI-powered life companion.")
        
        # Setup form
        with st.form("setup_form"):
            st.subheader("Personal Information")
            
            col1, col2 = st.columns(2)
            
            with col1:
                user_name = st.text_input("What should we call you?", placeholder="Enter your name")
                timezone = st.selectbox("Your Timezone", [
                    "UTC", "US/Eastern", "US/Central", "US/Mountain", "US/Pacific",
                    "Europe/London", "Europe/Paris", "Asia/Tokyo", "Asia/Shanghai"
                ])
            
            with col2:
                preferred_language = st.selectbox("Preferred Language", ["English", "Spanish", "French", "German"])
                notification_preferences = st.multiselect(
                    "Notification Preferences",
                    ["Task Reminders", "Mood Check-ins", "Agent Suggestions", "Marketplace Updates"]
                )
            
            st.subheader("API Configuration")
            st.write("To use Smilo's AI features, please provide your API keys:")
            
            col1, col2 = st.columns(2)
            
            with col1:
                groq_key = st.text_input("Groq API Key", type="password", 
                                       help="Get your free API key from console.groq.com")
            
            with col2:
                gemini_key = st.text_input("Gemini API Key", type="password",
                                         help="Get your free API key from makersuite.google.com")
            
            st.subheader("Initial Preferences")
            
            primary_goals = st.multiselect(
                "What are your primary goals with Smilo?",
                ["Productivity", "Emotional Well-being", "Task Automation", "Learning", "Entertainment", "Health"]
            )
            
            daily_routine = st.text_area(
                "Tell us about your typical day (optional)",
                placeholder="This helps us provide better suggestions..."
            )
            
            submitted = st.form_submit_button("🚀 Start My Smilo Journey")
            
            if submitted:
                if user_name:
                    # Save setup information
                    st.session_state.user_name = user_name
                    st.session_state.timezone = timezone
                    st.session_state.preferred_language = preferred_language
                    st.session_state.notification_preferences = notification_preferences
                    st.session_state.primary_goals = primary_goals
                    st.session_state.daily_routine = daily_routine
                    st.session_state.setup_complete = True
                    
                    # Store API keys if provided
                    if groq_key:
                        st.session_state.groq_api_key = groq_key
                    if gemini_key:
                        st.session_state.gemini_api_key = gemini_key
                    
                    st.success(f"Welcome to Smilo, {user_name}! 🎉")
                    st.balloons()
                    st.rerun()
                else:
                    st.error("Please enter your name to continue.")
        
        # Demo mode option
        st.markdown("---")
        st.subheader("Try Demo Mode")
        st.write("Want to explore Smilo without setup? Use demo mode with limited features.")
        
        if st.button("🎮 Enter Demo Mode"):
            st.session_state.user_name = "Demo User"
            st.session_state.setup_complete = True
            st.session_state.demo_mode = True
            load_demo_data()  # Load demo data
            st.success("Demo mode activated with sample data! 🎉")
            st.rerun()
    
    def _render_header(self):
        """Render the main header"""
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.markdown(f"""
            <div class="main-header">
                <h1>{APP_ICON} {APP_TITLE}</h1>
                <p style="font-size: 1.1em; margin: 0;">Hello, {st.session_state.user_name}! {TAGLINE}</p>
            </div>
            """, unsafe_allow_html=True)
    
    def _render_navigation(self):
        """Render the navigation menu"""
        
        # Sidebar navigation
        with st.sidebar:
            st.markdown(f"### {APP_ICON} Navigation")
            
            selected = option_menu(
                menu_title=None,
                options=["Dashboard", "Personal Task Agent", "Emotional Support Agent", "Action Agent", "Agent Marketplace", "Settings"],
                icons=["house", "calendar-check", "heart", "lightning", "shop", "gear"],
                menu_icon="cast",
                default_index=0,
                styles={
                    "container": {"padding": "0!important", "background-color": "#fafafa"},
                    "icon": {"color": "#667eea", "font-size": "18px"}, 
                    "nav-link": {"font-size": "16px", "text-align": "left", "margin":"0px", "--hover-color": "#eee"},
                    "nav-link-selected": {"background-color": "#667eea"},
                }
            )
            
            st.session_state.current_page = selected
            
            # Quick stats in sidebar
            st.markdown("---")
            st.markdown("### 📊 Quick Stats")
            
            # Get stats from agents
            task_summary = self.personal_task_agent.get_task_summary()
            emotional_summary = self.emotional_support_agent.get_emotional_summary()
            action_summary = self.action_agent.get_action_summary()
            
            st.metric("Pending Tasks", task_summary.get("pending_tasks", 0))
            st.metric("Journal Entries", emotional_summary.get("total_entries", 0))
            st.metric("Actions Executed", action_summary.get("total_actions", 0))
            
            # Quick actions
            st.markdown("---")
            st.markdown("### ⚡ Quick Actions")
            
            if st.button("📝 Quick Journal"):
                st.session_state.current_page = "Emotional Support Agent"
                st.rerun()
            
            if st.button("➕ Add Task"):
                st.session_state.current_page = "Personal Task Agent"
                st.rerun()
            
            if st.button("🛍️ Browse Agents"):
                st.session_state.current_page = "Agent Marketplace"
                st.rerun()
    
    def _render_dashboard(self):
        """Render the main dashboard"""
        st.header("🏠 Dashboard")
        st.write(f"Welcome back, {st.session_state.user_name}! Here's your personalized overview.")
        
        # Today's summary
        self._render_todays_summary()
        
        # Agent status cards
        st.subheader("🤖 Your AI Agents")
        self._render_agent_status_cards()
        
        # Recent activity
        col1, col2 = st.columns(2)
        
        with col1:
            self._render_recent_activity()
        
        with col2:
            self._render_mood_insights()
        
        # Smart suggestions
        st.subheader("💡 Smart Suggestions")
        self._render_smart_suggestions()
        
        # Demo data loader (if not in demo mode and no data exists)
        if not st.session_state.get('demo_mode', False) and not is_demo_data_loaded():
            if not any([st.session_state.get('tasks'), st.session_state.get('journal_entries'), st.session_state.get('action_history')]):
                st.markdown("---")
                st.subheader("🎮 Try with Sample Data")
                st.write("Want to see Smilo in action? Load some sample data to explore all features!")
                
                if st.button("📊 Load Sample Data"):
                    load_demo_data()
                    st.success("Sample data loaded! Explore all the features now! 🎉")
                    st.rerun()
    
    def _render_todays_summary(self):
        """Render today's summary section"""
        st.subheader(f"📅 Today's Summary - {datetime.now().strftime('%B %d, %Y')}")
        
        # Get data from all agents
        task_summary = self.personal_task_agent.get_task_summary()
        emotional_summary = self.emotional_support_agent.get_emotional_summary()
        action_summary = self.action_agent.get_action_summary()
        
        # Create metrics row
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric(
                label="📋 Tasks",
                value=task_summary.get("pending_tasks", 0),
                delta=f"{task_summary.get('completion_rate', 0):.0f}% complete"
            )
        
        with col2:
            mood_status = "😊" if emotional_summary.get("avg_mood", 5) > 6 else "😐" if emotional_summary.get("avg_mood", 5) > 4 else "😔"
            st.metric(
                label="😊 Mood",
                value=mood_status,
                delta=f"{emotional_summary.get('avg_mood', 5):.1f}/10" if emotional_summary.get("status") != "no_data" else "No data"
            )
        
        with col3:
            st.metric(
                label="⚡ Actions",
                value=action_summary.get("recent_actions", 0),
                delta=f"{action_summary.get('total_spent', 0):.3f} SOL spent"
            )
        
        with col4:
            # Calculate productivity score
            productivity_score = min(100, (task_summary.get("completion_rate", 0) + 
                                         (10 - emotional_summary.get("avg_stress", 5)) * 10))
            st.metric(
                label="🎯 Productivity",
                value=f"{productivity_score:.0f}%",
                delta="Good" if productivity_score > 70 else "Needs focus"
            )
        
        with col5:
            total_balance = (st.session_state.get("solana_balance", 10) + 
                           st.session_state.get("marketplace_balance", 5))
            st.metric(
                label="💰 SOL Balance",
                value=f"{total_balance:.2f}",
                delta="SOL"
            )
        
        # Daily motivation
        st.markdown("---")
        motivation_messages = [
            "🌟 Every small step counts towards your goals!",
            "💪 You're building great habits - keep it up!",
            "🚀 Today is full of possibilities!",
            "✨ Your future self will thank you for today's efforts!",
            "🎯 Focus on progress, not perfection!",
            "🌱 Growth happens one day at a time!",
            "🔥 You've got this - stay motivated!"
        ]
        
        import random
        daily_motivation = random.choice(motivation_messages)
        st.info(f"**Daily Motivation:** {daily_motivation}")
    
    def _render_agent_status_cards(self):
        """Render agent status cards"""
        cols = st.columns(len(AGENTS))
        
        for i, (agent_key, agent_info) in enumerate(AGENTS.items()):
            with cols[i]:
                # Get agent-specific data
                if agent_key == "personal_task":
                    summary = self.personal_task_agent.get_task_summary()
                    status_text = f"{summary.get('pending_tasks', 0)} pending tasks"
                    status_color = "🟢" if summary.get('pending_tasks', 0) < 5 else "🟡"
                
                elif agent_key == "emotional_support":
                    summary = self.emotional_support_agent.get_emotional_summary()
                    if summary.get("status") == "no_data":
                        status_text = "No recent data"
                        status_color = "⚪"
                    else:
                        mood_state = summary.get("emotional_state", "neutral")
                        status_text = f"Feeling {mood_state}"
                        status_color = "🟢" if mood_state == "positive" else "🔴" if mood_state == "needs_support" else "🟡"
                
                elif agent_key == "action_agent":
                    summary = self.action_agent.get_action_summary()
                    status_text = f"{summary.get('recent_actions', 0)} recent actions"
                    status_color = "🟢" if summary.get('recent_actions', 0) > 0 else "⚪"
                
                # Create agent card
                st.markdown(f"""
                <div class="agent-card">
                    <h4>{agent_info['icon']} {agent_info['name']}</h4>
                    <p style="font-size: 0.9em; color: #666;">{agent_info['description']}</p>
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 10px;">
                        <span style="font-size: 0.8em;">{status_color} {status_text}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Quick action button
                if st.button(f"Open {agent_info['name']}", key=f"open_{agent_key}"):
                    page_mapping = {
                        "personal_task": "Personal Task Agent",
                        "emotional_support": "Emotional Support Agent",
                        "action_agent": "Action Agent"
                    }
                    st.session_state.current_page = page_mapping.get(agent_key, "Dashboard")
                    st.rerun()
    
    def _render_recent_activity(self):
        """Render recent activity feed"""
        st.subheader("📈 Recent Activity")
        
        activities = []
        
        # Collect recent activities from all agents
        if hasattr(st.session_state, 'tasks') and st.session_state.tasks:
            recent_tasks = sorted(st.session_state.tasks, 
                                key=lambda x: x.get('created_at', ''), reverse=True)[:3]
            for task in recent_tasks:
                activities.append({
                    "time": task.get('created_at', 'Unknown'),
                    "icon": "✅" if task.get('completed') else "📋",
                    "text": f"Task: {task.get('title', 'Unknown')[:30]}...",
                    "type": "task"
                })
        
        if hasattr(st.session_state, 'journal_entries') and st.session_state.journal_entries:
            recent_entries = sorted(st.session_state.journal_entries,
                                  key=lambda x: f"{x.get('date', '')} {x.get('time', '')}", reverse=True)[:3]
            for entry in recent_entries:
                activities.append({
                    "time": f"{entry.get('date', '')} {entry.get('time', '')}",
                    "icon": "💝",
                    "text": f"Journal entry - feeling {entry.get('emotion', 'calm')}",
                    "type": "journal"
                })
        
        if hasattr(st.session_state, 'action_history') and st.session_state.action_history:
            recent_actions = sorted(st.session_state.action_history,
                                  key=lambda x: x.get('timestamp', ''), reverse=True)[:3]
            for action in recent_actions:
                activities.append({
                    "time": action.get('timestamp', 'Unknown'),
                    "icon": "⚡",
                    "text": f"Action: {action.get('action_name', 'Unknown')}",
                    "type": "action"
                })
        
        # Sort all activities by time and display
        if activities:
            # Sort activities (simplified sorting)
            activities = sorted(activities, key=lambda x: x['time'], reverse=True)[:5]
            
            for activity in activities:
                st.write(f"{activity['icon']} {activity['text']}")
                st.caption(f"⏰ {activity['time']}")
                st.divider()
        else:
            st.info("No recent activity. Start using Smilo to see your activity here!")
    
    def _render_mood_insights(self):
        """Render mood insights"""
        st.subheader("😊 Mood Insights")
        
        if hasattr(st.session_state, 'mood_history') and st.session_state.mood_history:
            mood_df = pd.DataFrame(st.session_state.mood_history[-7:])  # Last 7 entries
            
            if not mood_df.empty:
                # Simple mood trend chart
                fig = px.line(
                    mood_df, 
                    x='date', 
                    y=['mood', 'stress'],
                    title="Mood & Stress Trends",
                    color_discrete_map={'mood': '#4CAF50', 'stress': '#FF5722'}
                )
                
                fig.update_layout(
                    height=300,
                    showlegend=True,
                    xaxis_title="Date",
                    yaxis_title="Level (1-10)"
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Quick insights
                avg_mood = mood_df['mood'].mean()
                avg_stress = mood_df['stress'].mean()
                
                if avg_mood > 7:
                    st.success("🌟 Your mood has been great lately!")
                elif avg_mood < 4:
                    st.warning("💙 Consider some self-care activities.")
                else:
                    st.info("😊 Your mood is stable.")
                
                if avg_stress > 7:
                    st.error("😰 High stress detected. Try some relaxation techniques.")
                elif avg_stress < 4:
                    st.success("😌 You're managing stress well!")
            else:
                st.info("Start journaling to see your mood insights!")
        else:
            st.info("Start journaling to track your emotional well-being!")
    
    def _render_smart_suggestions(self):
        """Render AI-powered smart suggestions"""
        
        if st.button("🔮 Get Smart Suggestions for Today"):
            with st.spinner("Analyzing your data to generate personalized suggestions..."):
                # Gather context from all agents
                context = self._gather_comprehensive_context()
                
                # Generate suggestions using AI
                suggestions = self._generate_smart_suggestions(context)
                
                if suggestions:
                    col1, col2, col3 = st.columns(3)
                    
                    for i, suggestion in enumerate(suggestions[:3]):
                        with [col1, col2, col3][i]:
                            st.markdown(f"""
                            <div class="agent-card">
                                <h5>{suggestion.get('icon', '💡')} {suggestion.get('title', 'Suggestion')}</h5>
                                <p style="font-size: 0.9em;">{suggestion.get('description', '')}</p>
                                <small style="color: #666;">Priority: {suggestion.get('priority', 'Medium')}</small>
                            </div>
                            """, unsafe_allow_html=True)
                else:
                    st.info("No specific suggestions right now. Keep using Smilo to get personalized recommendations!")
    
    def _render_settings(self):
        """Render settings page"""
        st.header("⚙️ Settings")
        
        tab1, tab2, tab3, tab4 = st.tabs(["👤 Profile", "🔑 API Keys", "🔔 Notifications", "📊 Data"])
        
        with tab1:
            self._render_profile_settings()
        
        with tab2:
            self._render_api_settings()
        
        with tab3:
            self._render_notification_settings()
        
        with tab4:
            self._render_data_settings()
    
    def _render_profile_settings(self):
        """Render profile settings"""
        st.subheader("Profile Information")
        
        with st.form("profile_form"):
            name = st.text_input("Name", value=st.session_state.get('user_name', ''))
            timezone = st.selectbox("Timezone", 
                                  ["UTC", "US/Eastern", "US/Central", "US/Mountain", "US/Pacific"],
                                  index=0)
            language = st.selectbox("Language", ["English", "Spanish", "French", "German"])
            
            goals = st.multiselect(
                "Primary Goals",
                ["Productivity", "Emotional Well-being", "Task Automation", "Learning", "Entertainment", "Health"],
                default=st.session_state.get('primary_goals', [])
            )
            
            if st.form_submit_button("Update Profile"):
                st.session_state.user_name = name
                st.session_state.timezone = timezone
                st.session_state.preferred_language = language
                st.session_state.primary_goals = goals
                st.success("Profile updated successfully!")
    
    def _render_api_settings(self):
        """Render API settings"""
        st.subheader("API Configuration")
        st.write("Configure your AI service API keys for enhanced functionality.")
        
        with st.form("api_form"):
            groq_key = st.text_input("Groq API Key", type="password", 
                                   help="Used for LLM conversations and analysis")
            gemini_key = st.text_input("Gemini API Key", type="password",
                                     help="Used for content generation and insights")
            
            st.info("💡 These keys are stored locally in your session and are not sent to any external servers.")
            
            if st.form_submit_button("Update API Keys"):
                if groq_key:
                    st.session_state.groq_api_key = groq_key
                if gemini_key:
                    st.session_state.gemini_api_key = gemini_key
                st.success("API keys updated successfully!")
    
    def _render_notification_settings(self):
        """Render notification settings"""
        st.subheader("Notification Preferences")
        
        with st.form("notification_form"):
            task_reminders = st.checkbox("Task Reminders", value=True)
            mood_checkins = st.checkbox("Daily Mood Check-ins", value=True)
            agent_suggestions = st.checkbox("Agent Suggestions", value=True)
            marketplace_updates = st.checkbox("Marketplace Updates", value=False)
            
            reminder_frequency = st.selectbox("Reminder Frequency", 
                                            ["Every 2 hours", "Every 4 hours", "Twice daily", "Daily"])
            
            if st.form_submit_button("Update Notifications"):
                st.session_state.notification_preferences = {
                    "task_reminders": task_reminders,
                    "mood_checkins": mood_checkins,
                    "agent_suggestions": agent_suggestions,
                    "marketplace_updates": marketplace_updates,
                    "frequency": reminder_frequency
                }
                st.success("Notification preferences updated!")
    
    def _render_data_settings(self):
        """Render data management settings"""
        st.subheader("Data Management")
        
        # Data export
        st.subheader("📤 Export Data")
        if st.button("Export All Data"):
            data = {
                "tasks": st.session_state.get('tasks', []),
                "journal_entries": st.session_state.get('journal_entries', []),
                "mood_history": st.session_state.get('mood_history', []),
                "action_history": st.session_state.get('action_history', []),
                "rented_agents": st.session_state.get('rented_agents', [])
            }
            
            st.download_button(
                label="Download Data (JSON)",
                data=str(data),
                file_name=f"smilo_data_{datetime.now().strftime('%Y%m%d')}.json",
                mime="application/json"
            )
        
        # Data reset
        st.subheader("🗑️ Reset Data")
        st.warning("⚠️ This action cannot be undone!")
        
        if st.button("Reset All Data", type="secondary"):
            if st.button("Confirm Reset", type="primary"):
                # Clear all data
                for key in ['tasks', 'journal_entries', 'mood_history', 'action_history', 
                           'rented_agents', 'agent_interactions']:
                    if key in st.session_state:
                        del st.session_state[key]
                
                st.success("All data has been reset!")
                st.rerun()
    
    def _gather_comprehensive_context(self) -> Dict:
        """Gather comprehensive context from all agents"""
        context = {
            "user_name": st.session_state.get('user_name', 'User'),
            "current_time": datetime.now().strftime("%H:%M"),
            "current_date": datetime.now().strftime("%Y-%m-%d"),
            "day_of_week": datetime.now().strftime("%A"),
            "goals": st.session_state.get('primary_goals', [])
        }
        
        # Add agent-specific context
        context.update({
            "tasks": self.personal_task_agent.get_task_summary(),
            "emotional_state": self.emotional_support_agent.get_emotional_summary(),
            "actions": self.action_agent.get_action_summary()
        })
        
        return context
    
    def _generate_smart_suggestions(self, context: Dict) -> List[Dict]:
        """Generate smart suggestions based on context"""
        
        prompt = f"""
        Based on this user context: {context}
        
        Generate 3 personalized suggestions for improving their day. Consider:
        - Their current tasks and productivity
        - Their emotional state and well-being
        - Their recent actions and patterns
        - The time of day and day of week
        - Their stated goals
        
        Return suggestions as a JSON array with this format:
        [
            {{
                "title": "Suggestion Title",
                "description": "Brief description of what to do",
                "icon": "appropriate emoji",
                "priority": "High/Medium/Low",
                "category": "productivity/wellness/action"
            }}
        ]
        
        JSON:
        """
        
        try:
            response = llm_manager.chat_with_groq([{"role": "user", "content": prompt}])
            
            # Extract JSON from response
            import json
            json_start = response.find('[')
            json_end = response.rfind(']') + 1
            if json_start != -1 and json_end != -1:
                json_str = response[json_start:json_end]
                suggestions = json.loads(json_str)
                return suggestions[:3]
        except Exception as e:
            st.error(f"Error generating suggestions: {e}")
        
        # Fallback suggestions
        return [
            {
                "title": "Take a Mindful Break",
                "description": "Spend 5 minutes on deep breathing or meditation",
                "icon": "🧘",
                "priority": "Medium",
                "category": "wellness"
            },
            {
                "title": "Review Your Tasks",
                "description": "Check your task list and prioritize important items",
                "icon": "📋",
                "priority": "High",
                "category": "productivity"
            },
            {
                "title": "Plan Something Fun",
                "description": "Schedule an enjoyable activity for later today",
                "icon": "🎉",
                "priority": "Low",
                "category": "wellness"
            }
        ]

# Run the application
if __name__ == "__main__":
    app = SmiloApp()
    app.run()
