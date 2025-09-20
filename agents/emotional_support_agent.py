import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import plotly.express as px
import plotly.graph_objects as go
from utils.llm_clients import llm_manager
from utils.voice_utils import voice_manager

class EmotionalSupportAgent:
    """Emotional Support Agent for journaling, mindfulness, and emotional well-being"""
    
    def __init__(self):
        self.name = "Emotional Support Agent"
        self.icon = "💝"
        
        # Initialize session state for journal entries
        if 'journal_entries' not in st.session_state:
            st.session_state.journal_entries = []
        if 'mood_history' not in st.session_state:
            st.session_state.mood_history = []
        if 'current_conversation' not in st.session_state:
            st.session_state.current_conversation = []
    
    def render_interface(self):
        """Render the Emotional Support Agent interface"""
        st.header(f"{self.icon} {self.name}")
        st.write("I'm here to support your emotional well-being through journaling, mindfulness, and empathetic conversations.")
        
        # Tabs for different functionalities
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["📝 Journal", "💬 Chat Support", "📊 Mood Tracking", "🧘 Mindfulness", "🎤 Voice Journal"])
        
        with tab1:
            self._render_journal()
        
        with tab2:
            self._render_chat_support()
        
        with tab3:
            self._render_mood_tracking()
        
        with tab4:
            self._render_mindfulness()
        
        with tab5:
            self._render_voice_journal()
    
    def _render_journal(self):
        """Render journaling interface"""
        st.subheader("Daily Journal")
        st.write("Express your thoughts and feelings. I'll help you understand your emotional patterns.")
        
        # Journal entry form
        with st.form("journal_entry_form"):
            entry_text = st.text_area(
                "How are you feeling today?", 
                placeholder="Share your thoughts, feelings, experiences, or anything on your mind...",
                height=150
            )
            
            col1, col2 = st.columns(2)
            with col1:
                mood_rating = st.slider("Overall mood (1-10)", 1, 10, 5)
            with col2:
                stress_level = st.slider("Stress level (1-10)", 1, 10, 5)
            
            submitted = st.form_submit_button("Save Entry & Analyze")
            
            if submitted and entry_text.strip():
                # Analyze sentiment
                with st.spinner("Analyzing your emotional state..."):
                    sentiment_analysis = llm_manager.analyze_sentiment(entry_text)
                
                # Create journal entry
                new_entry = {
                    "id": len(st.session_state.journal_entries) + 1,
                    "date": datetime.now().strftime("%Y-%m-%d"),
                    "time": datetime.now().strftime("%H:%M"),
                    "text": entry_text,
                    "mood_rating": mood_rating,
                    "stress_level": stress_level,
                    "sentiment": sentiment_analysis.get("sentiment", "neutral"),
                    "emotion": sentiment_analysis.get("emotion", "calm"),
                    "ai_stress_level": sentiment_analysis.get("stress_level", 5),
                    "suggested_action": sentiment_analysis.get("suggested_action", "Take time for self-care")
                }
                
                st.session_state.journal_entries.append(new_entry)
                
                # Add to mood history
                mood_entry = {
                    "date": new_entry["date"],
                    "mood": mood_rating,
                    "stress": stress_level,
                    "sentiment": sentiment_analysis.get("sentiment", "neutral")
                }
                st.session_state.mood_history.append(mood_entry)
                
                # Display analysis results
                st.success("Journal entry saved! 📝")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.info(f"**Detected Emotion:** {sentiment_analysis.get('emotion', 'calm').title()}")
                    st.info(f"**Sentiment:** {sentiment_analysis.get('sentiment', 'neutral').title()}")
                
                with col2:
                    st.info(f"**AI Stress Assessment:** {sentiment_analysis.get('stress_level', 5)}/10")
                    if sentiment_analysis.get("stress_level", 5) > 7:
                        st.warning("High stress detected! Consider some relaxation techniques.")
                
                # Suggested action
                st.markdown(f"**💡 Suggestion:** {sentiment_analysis.get('suggested_action', 'Take time for self-care')}")
                
                # Generate empathetic response
                response = llm_manager.generate_mindfulness_response(
                    entry_text, 
                    sentiment_analysis.get('emotion', 'calm')
                )
                
                st.markdown("### 🤗 Smilo's Response:")
                st.markdown(f"*{response}*")
                
                # Add voice option for response
                voice_manager.create_audio_player_widget(response, key="journal_response")
                
                st.rerun()
        
        # Display recent journal entries
        if st.session_state.journal_entries:
            st.subheader("Recent Journal Entries")
            
            # Show last 5 entries
            recent_entries = sorted(st.session_state.journal_entries, 
                                  key=lambda x: f"{x['date']} {x['time']}", reverse=True)[:5]
            
            for entry in recent_entries:
                with st.expander(f"📅 {entry['date']} at {entry['time']} - {entry['emotion'].title()}"):
                    st.write(f"**Mood:** {entry['mood_rating']}/10 | **Stress:** {entry['stress_level']}/10")
                    st.write(f"**Sentiment:** {entry['sentiment'].title()} | **Emotion:** {entry['emotion'].title()}")
                    st.write("---")
                    st.write(entry['text'])
                    st.write("---")
                    st.markdown(f"**💡 AI Suggestion:** {entry['suggested_action']}")
        else:
            st.info("Start your emotional wellness journey by writing your first journal entry above! ✨")
    
    def _render_chat_support(self):
        """Render empathetic chat support"""
        st.subheader("Emotional Support Chat")
        st.write("Talk to me about anything that's on your mind. I'm here to listen and support you. 💙")
        
        # Display conversation history
        if st.session_state.current_conversation:
            st.subheader("Our Conversation")
            for i, message in enumerate(st.session_state.current_conversation):
                if message["role"] == "user":
                    st.chat_message("user").write(message["content"])
                else:
                    st.chat_message("assistant").write(message["content"])
                    # Add voice option for AI responses
                    voice_manager.create_audio_player_widget(message["content"], key=f"chat_response_{i}")
        
        # Chat input
        user_input = st.chat_input("Share what's on your mind...")
        
        if user_input:
            # Add user message to conversation
            st.session_state.current_conversation.append({
                "role": "user",
                "content": user_input
            })
            
            # Analyze emotion and generate response
            with st.spinner("Thinking about how to best support you..."):
                sentiment = llm_manager.analyze_sentiment(user_input)
                response = llm_manager.generate_mindfulness_response(
                    user_input, 
                    sentiment.get('emotion', 'neutral')
                )
            
            # Add AI response to conversation
            st.session_state.current_conversation.append({
                "role": "assistant",
                "content": response
            })
            
            st.rerun()
        
        # Clear conversation button
        if st.session_state.current_conversation:
            if st.button("🔄 Start New Conversation"):
                st.session_state.current_conversation = []
                st.rerun()
    
    def _render_mood_tracking(self):
        """Render mood tracking and analytics"""
        st.subheader("Mood Tracking & Insights")
        
        if not st.session_state.mood_history:
            st.info("Start journaling to see your mood patterns and insights! 📊")
            return
        
        # Create mood dataframe
        mood_df = pd.DataFrame(st.session_state.mood_history)
        mood_df['date'] = pd.to_datetime(mood_df['date'])
        
        # Mood trend chart
        st.subheader("📈 Mood Trends")
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=mood_df['date'],
            y=mood_df['mood'],
            mode='lines+markers',
            name='Mood',
            line=dict(color='#4CAF50', width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Scatter(
            x=mood_df['date'],
            y=mood_df['stress'],
            mode='lines+markers',
            name='Stress',
            line=dict(color='#FF5722', width=3),
            marker=dict(size=8)
        ))
        
        fig.update_layout(
            title="Mood and Stress Levels Over Time",
            xaxis_title="Date",
            yaxis_title="Level (1-10)",
            hovermode='x unified',
            template="plotly_white"
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Sentiment distribution
        st.subheader("😊 Sentiment Distribution")
        sentiment_counts = mood_df['sentiment'].value_counts()
        
        fig_pie = px.pie(
            values=sentiment_counts.values,
            names=sentiment_counts.index,
            title="Distribution of Emotional Sentiments",
            color_discrete_map={
                'positive': '#4CAF50',
                'neutral': '#FFC107',
                'negative': '#FF5722'
            }
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        
        # Insights
        st.subheader("🔍 Insights")
        
        avg_mood = mood_df['mood'].mean()
        avg_stress = mood_df['stress'].mean()
        most_common_sentiment = mood_df['sentiment'].mode().iloc[0] if not mood_df.empty else "neutral"
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Average Mood", f"{avg_mood:.1f}/10")
        
        with col2:
            st.metric("Average Stress", f"{avg_stress:.1f}/10")
        
        with col3:
            st.metric("Most Common Sentiment", most_common_sentiment.title())
        
        # Weekly insights
        if len(mood_df) >= 7:
            st.subheader("📅 Weekly Insights")
            recent_week = mood_df.tail(7)
            week_avg_mood = recent_week['mood'].mean()
            week_avg_stress = recent_week['stress'].mean()
            
            mood_trend = "improving" if week_avg_mood > avg_mood else "declining" if week_avg_mood < avg_mood else "stable"
            stress_trend = "increasing" if week_avg_stress > avg_stress else "decreasing" if week_avg_stress < avg_stress else "stable"
            
            st.write(f"📊 Your mood has been **{mood_trend}** this week (avg: {week_avg_mood:.1f})")
            st.write(f"😤 Your stress levels are **{stress_trend}** this week (avg: {week_avg_stress:.1f})")
    
    def _render_mindfulness(self):
        """Render mindfulness exercises and techniques"""
        st.subheader("Mindfulness & Wellness")
        st.write("Take a moment for yourself with these mindfulness exercises and wellness tips.")
        
        # Quick mindfulness exercises
        st.subheader("🧘 Quick Exercises")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🌬️ Breathing Exercise", use_container_width=True):
                self._show_breathing_exercise()
        
        with col2:
            if st.button("🙏 Gratitude Practice", use_container_width=True):
                self._show_gratitude_practice()
        
        col3, col4 = st.columns(2)
        
        with col3:
            if st.button("🧠 Mindful Moment", use_container_width=True):
                self._show_mindful_moment()
        
        with col4:
            if st.button("💪 Affirmations", use_container_width=True):
                self._show_affirmations()
        
        # Personalized wellness tips
        st.subheader("🌟 Personalized Wellness Tips")
        
        if st.button("Get Personalized Wellness Advice"):
            # Analyze recent mood data for personalized tips
            context = "general wellness"
            if st.session_state.mood_history:
                recent_moods = st.session_state.mood_history[-5:]  # Last 5 entries
                avg_mood = sum(entry['mood'] for entry in recent_moods) / len(recent_moods)
                avg_stress = sum(entry['stress'] for entry in recent_moods) / len(recent_moods)
                
                context = f"Recent mood average: {avg_mood:.1f}/10, stress average: {avg_stress:.1f}/10"
            
            with st.spinner("Creating personalized wellness advice..."):
                prompt = f"""
                Based on this context: {context}
                
                Provide 3-5 personalized wellness tips that are practical, actionable, and encouraging.
                Focus on emotional well-being, stress management, and daily happiness.
                Keep each tip concise but meaningful.
                """
                
                response = llm_manager.chat_with_groq([{"role": "user", "content": prompt}])
                
                st.markdown("### 🌈 Your Personalized Wellness Tips:")
                st.markdown(response)
                
                # Add voice option
                voice_manager.create_audio_player_widget(response, key="wellness_tips")
    
    def _render_voice_journal(self):
        """Render voice journaling interface"""
        st.subheader("Voice Journal")
        st.write("Sometimes it's easier to speak your thoughts. Use voice journaling for a more natural experience.")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            if st.button("🎤 Start Voice Recording", use_container_width=True):
                with st.spinner("Listening for your voice..."):
                    transcribed_text = voice_manager.speech_to_text()
                    
                    if transcribed_text:
                        st.success("Voice recorded successfully!")
                        st.write("**Transcribed text:**")
                        st.write(transcribed_text)
                        
                        # Store in session state for processing
                        st.session_state.temp_voice_entry = transcribed_text
                    else:
                        st.error("Could not capture voice. Please try again.")
        
        with col2:
            st.info("💡 **Tip:** Speak clearly and pause when finished.")
        
        # Process voice entry if available
        if hasattr(st.session_state, 'temp_voice_entry') and st.session_state.temp_voice_entry:
            st.subheader("Process Your Voice Entry")
            
            # Show transcribed text (editable)
            edited_text = st.text_area(
                "Review and edit your transcribed text:",
                value=st.session_state.temp_voice_entry,
                height=100
            )
            
            col1, col2 = st.columns(2)
            with col1:
                mood_rating = st.slider("How do you feel? (1-10)", 1, 10, 5, key="voice_mood")
            with col2:
                stress_level = st.slider("Stress level (1-10)", 1, 10, 5, key="voice_stress")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("💾 Save Voice Entry"):
                    # Process the same way as text journal
                    with st.spinner("Analyzing your voice entry..."):
                        sentiment_analysis = llm_manager.analyze_sentiment(edited_text)
                    
                    new_entry = {
                        "id": len(st.session_state.journal_entries) + 1,
                        "date": datetime.now().strftime("%Y-%m-%d"),
                        "time": datetime.now().strftime("%H:%M"),
                        "text": edited_text,
                        "mood_rating": mood_rating,
                        "stress_level": stress_level,
                        "sentiment": sentiment_analysis.get("sentiment", "neutral"),
                        "emotion": sentiment_analysis.get("emotion", "calm"),
                        "ai_stress_level": sentiment_analysis.get("stress_level", 5),
                        "suggested_action": sentiment_analysis.get("suggested_action", "Take time for self-care"),
                        "entry_type": "voice"
                    }
                    
                    st.session_state.journal_entries.append(new_entry)
                    
                    # Add to mood history
                    mood_entry = {
                        "date": new_entry["date"],
                        "mood": mood_rating,
                        "stress": stress_level,
                        "sentiment": sentiment_analysis.get("sentiment", "neutral")
                    }
                    st.session_state.mood_history.append(mood_entry)
                    
                    # Generate and speak response
                    response = llm_manager.generate_mindfulness_response(
                        edited_text, 
                        sentiment_analysis.get('emotion', 'calm')
                    )
                    
                    st.success("Voice journal entry saved! 🎤")
                    st.markdown("### 🤗 Smilo's Response:")
                    st.markdown(f"*{response}*")
                    
                    # Auto-play response
                    voice_manager.create_audio_player_widget(response, key="voice_journal_response")
                    
                    # Clear temp entry
                    del st.session_state.temp_voice_entry
                    st.rerun()
            
            with col2:
                if st.button("🗑️ Discard"):
                    del st.session_state.temp_voice_entry
                    st.rerun()
    
    def _show_breathing_exercise(self):
        """Show breathing exercise"""
        st.markdown("""
        ### 🌬️ 4-7-8 Breathing Exercise
        
        1. **Inhale** through your nose for **4 counts**
        2. **Hold** your breath for **7 counts**
        3. **Exhale** through your mouth for **8 counts**
        4. **Repeat** 3-4 times
        
        *This exercise helps reduce anxiety and promote relaxation.*
        """)
        
        # Add guided breathing timer (simplified version)
        if st.button("Start Guided Breathing"):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            import time
            
            for cycle in range(3):
                # Inhale (4 seconds)
                status_text.text(f"Cycle {cycle + 1}: Inhale... 🌬️")
                for i in range(4):
                    progress_bar.progress((i + 1) / 12)
                    time.sleep(1)
                
                # Hold (7 seconds)
                status_text.text(f"Cycle {cycle + 1}: Hold... 🫁")
                for i in range(4, 11):
                    progress_bar.progress((i + 1) / 12)
                    time.sleep(1)
                
                # Exhale (8 seconds)
                status_text.text(f"Cycle {cycle + 1}: Exhale... 😌")
                for i in range(11, 12):
                    progress_bar.progress((i + 1) / 12)
                    time.sleep(1)
            
            status_text.text("Great job! You've completed the breathing exercise. 🎉")
            progress_bar.progress(1.0)
    
    def _show_gratitude_practice(self):
        """Show gratitude practice"""
        st.markdown("""
        ### 🙏 Gratitude Practice
        
        Take a moment to reflect on what you're grateful for today:
        """)
        
        gratitude_items = []
        for i in range(3):
            item = st.text_input(f"I'm grateful for... #{i+1}", key=f"gratitude_{i}")
            if item:
                gratitude_items.append(item)
        
        if gratitude_items:
            st.markdown("### Your Gratitude List:")
            for item in gratitude_items:
                st.write(f"✨ {item}")
            
            st.markdown("*Practicing gratitude regularly can improve mood and overall well-being.*")
    
    def _show_mindful_moment(self):
        """Show mindful moment exercise"""
        st.markdown("""
        ### 🧠 Mindful Moment
        
        Take 30 seconds to practice mindfulness:
        
        1. **Notice** 5 things you can see
        2. **Listen** to 4 things you can hear
        3. **Feel** 3 things you can touch
        4. **Identify** 2 things you can smell
        5. **Think** of 1 thing you can taste
        
        *This 5-4-3-2-1 technique helps ground you in the present moment.*
        """)
    
    def _show_affirmations(self):
        """Show positive affirmations"""
        affirmations = [
            "I am worthy of love and happiness.",
            "I choose to focus on what I can control.",
            "I am resilient and can handle challenges.",
            "I deserve peace and joy in my life.",
            "I am growing and learning every day.",
            "I trust in my ability to make good decisions.",
            "I am grateful for this moment.",
            "I choose to be kind to myself.",
            "I have the strength to overcome difficulties.",
            "I am exactly where I need to be right now."
        ]
        
        import random
        selected_affirmation = random.choice(affirmations)
        
        st.markdown(f"""
        ### 💪 Your Daily Affirmation
        
        > **"{selected_affirmation}"**
        
        *Repeat this affirmation to yourself throughout the day.*
        """)
        
        # Add voice option for affirmation
        voice_manager.create_audio_player_widget(selected_affirmation, key="affirmation")
        
        if st.button("Get Another Affirmation"):
            st.rerun()
    
    def get_emotional_summary(self) -> Dict:
        """Get emotional state summary for other agents"""
        if not st.session_state.mood_history:
            return {"status": "no_data"}
        
        recent_entries = st.session_state.mood_history[-3:]  # Last 3 entries
        avg_mood = sum(entry['mood'] for entry in recent_entries) / len(recent_entries)
        avg_stress = sum(entry['stress'] for entry in recent_entries) / len(recent_entries)
        
        # Determine overall emotional state
        if avg_mood >= 7 and avg_stress <= 4:
            emotional_state = "positive"
        elif avg_mood <= 4 or avg_stress >= 7:
            emotional_state = "needs_support"
        else:
            emotional_state = "neutral"
        
        return {
            "status": "active",
            "avg_mood": avg_mood,
            "avg_stress": avg_stress,
            "emotional_state": emotional_state,
            "total_entries": len(st.session_state.journal_entries)
        }
