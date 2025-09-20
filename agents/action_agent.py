import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import json
import random
from utils.llm_clients import llm_manager

class ActionAgent:
    """Action Agent for executing real-world microtasks and services"""
    
    def __init__(self):
        self.name = "Action Agent"
        self.icon = "⚡"
        
        # Initialize session state for actions
        if 'action_history' not in st.session_state:
            st.session_state.action_history = []
        if 'pending_actions' not in st.session_state:
            st.session_state.pending_actions = []
        if 'solana_balance' not in st.session_state:
            st.session_state.solana_balance = 10.0  # Mock balance for demo
    
    def render_interface(self):
        """Render the Action Agent interface"""
        st.header(f"{self.icon} {self.name}")
        st.write("I can execute real-world microtasks and services for you using Solana microtransactions!")
        
        # Display mock Solana balance
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.metric(
                label="💰 Solana Balance", 
                value=f"{st.session_state.solana_balance:.3f} SOL",
                delta=None
            )
        
        # Tabs for different functionalities
        tab1, tab2, tab3, tab4 = st.tabs(["🛍️ Quick Actions", "📋 Action History", "⚙️ Custom Actions", "🤝 Smart Suggestions"])
        
        with tab1:
            self._render_quick_actions()
        
        with tab2:
            self._render_action_history()
        
        with tab3:
            self._render_custom_actions()
        
        with tab4:
            self._render_smart_suggestions()
    
    def _render_quick_actions(self):
        """Render quick action buttons"""
        st.subheader("Quick Actions")
        st.write("Execute common tasks with just one click!")
        
        # Food & Delivery
        st.markdown("### 🍕 Food & Delivery")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("☕ Order Coffee", use_container_width=True):
                self._execute_action("Order Coffee", 0.02, "Ordering your favorite coffee from nearby café")
        
        with col2:
            if st.button("🍕 Order Food", use_container_width=True):
                self._execute_action("Order Food", 0.05, "Ordering food delivery based on your preferences")
        
        with col3:
            if st.button("🛒 Grocery Delivery", use_container_width=True):
                self._execute_action("Grocery Delivery", 0.08, "Ordering groceries from your usual list")
        
        # Transportation
        st.markdown("### 🚗 Transportation")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🚕 Book Ride", use_container_width=True):
                self._execute_action("Book Ride", 0.03, "Booking a ride to your destination")
        
        with col2:
            if st.button("🚌 Public Transit", use_container_width=True):
                self._execute_action("Public Transit Info", 0.01, "Getting real-time public transit information")
        
        with col3:
            if st.button("🅿️ Find Parking", use_container_width=True):
                self._execute_action("Find Parking", 0.015, "Finding available parking spots nearby")
        
        # Services
        st.markdown("### 🏠 Services")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🧹 Book Cleaning", use_container_width=True):
                self._execute_action("Book Cleaning", 0.1, "Scheduling home cleaning service")
        
        with col2:
            if st.button("🔧 Handyman", use_container_width=True):
                self._execute_action("Book Handyman", 0.12, "Booking handyman for home repairs")
        
        with col3:
            if st.button("💡 Pay Bills", use_container_width=True):
                self._execute_action("Pay Bills", 0.005, "Paying your pending utility bills")
        
        # Entertainment & Wellness
        st.markdown("### 🎯 Entertainment & Wellness")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🎬 Movie Tickets", use_container_width=True):
                self._execute_action("Book Movie Tickets", 0.04, "Booking movie tickets for tonight")
        
        with col2:
            if st.button("💆 Spa Appointment", use_container_width=True):
                self._execute_action("Book Spa", 0.15, "Booking relaxing spa appointment")
        
        with col3:
            if st.button("🏃 Gym Session", use_container_width=True):
                self._execute_action("Book Gym", 0.06, "Booking gym session or fitness class")
    
    def _render_action_history(self):
        """Render action execution history"""
        st.subheader("Action History")
        
        if not st.session_state.action_history:
            st.info("No actions executed yet. Try some quick actions above! ⚡")
            return
        
        # Display recent actions
        recent_actions = sorted(st.session_state.action_history, 
                              key=lambda x: x['timestamp'], reverse=True)
        
        for action in recent_actions:
            with st.container():
                col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
                
                with col1:
                    status_icon = "✅" if action['status'] == 'completed' else "⏳" if action['status'] == 'pending' else "❌"
                    st.write(f"{status_icon} **{action['action_name']}**")
                    st.caption(action['description'])
                
                with col2:
                    st.write(f"💰 {action['cost']:.3f} SOL")
                
                with col3:
                    st.write(f"📅 {action['timestamp'][:10]}")
                    st.caption(action['timestamp'][11:16])
                
                with col4:
                    status_color = {
                        'completed': '🟢',
                        'pending': '🟡', 
                        'failed': '🔴'
                    }
                    st.write(f"{status_color.get(action['status'], '⚪')} {action['status'].title()}")
                
                st.divider()
        
        # Action statistics
        if len(st.session_state.action_history) > 0:
            st.subheader("📊 Action Statistics")
            
            total_actions = len(st.session_state.action_history)
            total_spent = sum(action['cost'] for action in st.session_state.action_history)
            completed_actions = len([a for a in st.session_state.action_history if a['status'] == 'completed'])
            success_rate = (completed_actions / total_actions) * 100 if total_actions > 0 else 0
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Actions", total_actions)
            
            with col2:
                st.metric("Total Spent", f"{total_spent:.3f} SOL")
            
            with col3:
                st.metric("Completed", completed_actions)
            
            with col4:
                st.metric("Success Rate", f"{success_rate:.1f}%")
    
    def _render_custom_actions(self):
        """Render custom action creation"""
        st.subheader("Custom Actions")
        st.write("Create personalized actions tailored to your specific needs!")
        
        # Custom action form
        with st.form("custom_action_form"):
            action_name = st.text_input("Action Name", placeholder="e.g., 'Order my usual lunch'")
            
            col1, col2 = st.columns(2)
            with col1:
                action_category = st.selectbox(
                    "Category",
                    ["Food & Delivery", "Transportation", "Services", "Entertainment", "Shopping", "Health & Wellness", "Other"]
                )
            
            with col2:
                estimated_cost = st.number_input("Estimated Cost (SOL)", min_value=0.001, max_value=1.0, value=0.05, step=0.001)
            
            action_description = st.text_area(
                "Detailed Description",
                placeholder="Describe exactly what you want this action to do..."
            )
            
            # Advanced options
            with st.expander("⚙️ Advanced Options"):
                recurring = st.checkbox("Make this a recurring action")
                if recurring:
                    recurrence_frequency = st.selectbox("Frequency", ["Daily", "Weekly", "Monthly"])
                
                priority = st.selectbox("Priority", ["Low", "Medium", "High"])
                
                require_confirmation = st.checkbox("Require confirmation before execution", value=True)
            
            submitted = st.form_submit_button("Create Custom Action")
            
            if submitted and action_name and action_description:
                custom_action = {
                    "id": f"custom_{len(st.session_state.action_history) + 1}",
                    "name": action_name,
                    "category": action_category,
                    "description": action_description,
                    "cost": estimated_cost,
                    "priority": priority,
                    "recurring": recurring,
                    "require_confirmation": require_confirmation,
                    "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                
                # Store custom action (in real app, this would be saved to database)
                if 'custom_actions' not in st.session_state:
                    st.session_state.custom_actions = []
                
                st.session_state.custom_actions.append(custom_action)
                st.success(f"Custom action '{action_name}' created successfully! 🎉")
                st.rerun()
        
        # Display existing custom actions
        if hasattr(st.session_state, 'custom_actions') and st.session_state.custom_actions:
            st.subheader("Your Custom Actions")
            
            for action in st.session_state.custom_actions:
                with st.container():
                    col1, col2, col3 = st.columns([3, 1, 1])
                    
                    with col1:
                        st.write(f"**{action['name']}**")
                        st.caption(f"{action['category']} • {action['description'][:100]}...")
                    
                    with col2:
                        st.write(f"💰 {action['cost']:.3f} SOL")
                        st.caption(f"Priority: {action['priority']}")
                    
                    with col3:
                        if st.button("▶️ Execute", key=f"exec_{action['id']}"):
                            if action['require_confirmation']:
                                if st.button(f"Confirm execution of '{action['name']}'?", key=f"confirm_{action['id']}"):
                                    self._execute_action(action['name'], action['cost'], action['description'])
                            else:
                                self._execute_action(action['name'], action['cost'], action['description'])
                    
                    st.divider()
    
    def _render_smart_suggestions(self):
        """Render AI-powered action suggestions"""
        st.subheader("Smart Action Suggestions")
        st.write("Let AI suggest actions based on your current context and needs! 🤖")
        
        # Get context from other agents
        context_info = self._gather_context()
        
        if st.button("🔮 Get Smart Suggestions"):
            with st.spinner("Analyzing your context and generating suggestions..."):
                suggestions = self._generate_action_suggestions(context_info)
                
                if suggestions:
                    st.subheader("💡 Recommended Actions:")
                    
                    for i, suggestion in enumerate(suggestions, 1):
                        with st.container():
                            col1, col2, col3 = st.columns([3, 1, 1])
                            
                            with col1:
                                st.write(f"**{i}. {suggestion['name']}**")
                                st.caption(suggestion['reason'])
                            
                            with col2:
                                st.write(f"💰 {suggestion['cost']:.3f} SOL")
                            
                            with col3:
                                if st.button("Execute", key=f"suggest_{i}"):
                                    self._execute_action(
                                        suggestion['name'],
                                        suggestion['cost'],
                                        suggestion['description']
                                    )
                            
                            st.divider()
        
        # Mood-based suggestions
        if hasattr(st.session_state, 'mood_history') and st.session_state.mood_history:
            st.subheader("🎭 Mood-Based Suggestions")
            
            if st.button("Suggest Actions Based on My Mood"):
                recent_mood = st.session_state.mood_history[-1] if st.session_state.mood_history else None
                
                if recent_mood:
                    mood_suggestions = self._get_mood_based_suggestions(recent_mood)
                    
                    st.write(f"Based on your recent mood ({recent_mood['sentiment']}) and stress level ({recent_mood['stress']}/10):")
                    
                    for suggestion in mood_suggestions:
                        col1, col2 = st.columns([3, 1])
                        
                        with col1:
                            st.write(f"• **{suggestion['name']}** - {suggestion['reason']}")
                        
                        with col2:
                            if st.button("Do it!", key=f"mood_{suggestion['name']}"):
                                self._execute_action(
                                    suggestion['name'],
                                    suggestion['cost'],
                                    suggestion['description']
                                )
        
        # Emergency actions
        st.subheader("🚨 Emergency & Urgent Actions")
        
        emergency_actions = [
            {"name": "Emergency Ride", "cost": 0.1, "description": "Book urgent transportation"},
            {"name": "Emergency Food", "cost": 0.08, "description": "Order quick food delivery"},
            {"name": "Emergency Cash", "cost": 0.05, "description": "Find nearest ATM or cash service"},
            {"name": "Emergency Contact", "cost": 0.02, "description": "Send emergency message to contacts"}
        ]
        
        cols = st.columns(len(emergency_actions))
        for i, action in enumerate(emergency_actions):
            with cols[i]:
                if st.button(f"🚨 {action['name']}", use_container_width=True):
                    self._execute_action(action['name'], action['cost'], action['description'], priority="urgent")
    
    def _execute_action(self, action_name: str, cost: float, description: str, priority: str = "normal"):
        """Execute an action (simulate real-world execution)"""
        
        # Check balance
        if st.session_state.solana_balance < cost:
            st.error(f"Insufficient balance! Need {cost:.3f} SOL, but you have {st.session_state.solana_balance:.3f} SOL")
            return
        
        # Deduct cost
        st.session_state.solana_balance -= cost
        
        # Simulate action execution
        action_id = f"action_{len(st.session_state.action_history) + 1}"
        
        # Random success rate (higher for lower cost actions)
        success_probability = max(0.7, 1 - (cost * 2))  # Higher cost = slightly lower success rate
        status = "completed" if random.random() < success_probability else "failed"
        
        # Create action record
        action_record = {
            "id": action_id,
            "action_name": action_name,
            "description": description,
            "cost": cost,
            "status": status,
            "priority": priority,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "estimated_completion": (datetime.now() + timedelta(minutes=random.randint(5, 60))).strftime("%Y-%m-%d %H:%M:%S")
        }
        
        st.session_state.action_history.append(action_record)
        
        # Show result
        if status == "completed":
            st.success(f"✅ {action_name} executed successfully! Cost: {cost:.3f} SOL")
            st.balloons()
        else:
            st.error(f"❌ {action_name} failed to execute. You've been refunded {cost:.3f} SOL")
            st.session_state.solana_balance += cost  # Refund on failure
        
        # Show updated balance
        st.info(f"💰 New balance: {st.session_state.solana_balance:.3f} SOL")
    
    def _gather_context(self) -> Dict:
        """Gather context from other agents and user state"""
        context = {
            "time_of_day": datetime.now().hour,
            "day_of_week": datetime.now().weekday(),
            "recent_actions": len(st.session_state.action_history),
            "balance": st.session_state.solana_balance
        }
        
        # Add task context if available
        if hasattr(st.session_state, 'tasks'):
            pending_tasks = len([t for t in st.session_state.tasks if not t.get('completed', False)])
            context["pending_tasks"] = pending_tasks
            context["has_high_priority_tasks"] = any(
                t.get('priority') == 'High' and not t.get('completed', False) 
                for t in st.session_state.tasks
            )
        
        # Add emotional context if available
        if hasattr(st.session_state, 'mood_history') and st.session_state.mood_history:
            recent_mood = st.session_state.mood_history[-1]
            context["recent_mood"] = recent_mood['mood']
            context["recent_stress"] = recent_mood['stress']
            context["recent_sentiment"] = recent_mood['sentiment']
        
        return context
    
    def _generate_action_suggestions(self, context: Dict) -> List[Dict]:
        """Generate AI-powered action suggestions"""
        
        prompt = f"""
        Based on this user context: {json.dumps(context)}
        
        Suggest 3-4 helpful actions that would improve their day. Consider:
        - Time of day and day of week
        - Their recent mood and stress levels
        - Their task load and priorities
        - Available balance for micro-transactions
        
        Return suggestions as a JSON array with this format:
        [
            {{
                "name": "Action Name",
                "description": "What this action does",
                "cost": 0.05,
                "reason": "Why this would help right now"
            }}
        ]
        
        JSON:
        """
        
        try:
            response = llm_manager.chat_with_groq([{"role": "user", "content": prompt}])
            
            # Extract JSON from response
            json_start = response.find('[')
            json_end = response.rfind(']') + 1
            if json_start != -1 and json_end != -1:
                json_str = response[json_start:json_end]
                suggestions = json.loads(json_str)
                return suggestions[:4]  # Limit to 4 suggestions
        except Exception as e:
            st.error(f"Error generating suggestions: {e}")
        
        # Fallback suggestions
        return [
            {
                "name": "Order Energizing Coffee",
                "description": "Get a coffee to boost your energy",
                "cost": 0.02,
                "reason": "Perfect for a productivity boost"
            },
            {
                "name": "Book Quick Meal",
                "description": "Order a healthy meal delivery",
                "cost": 0.05,
                "reason": "Fuel your body with good nutrition"
            }
        ]
    
    def _get_mood_based_suggestions(self, mood_data: Dict) -> List[Dict]:
        """Get action suggestions based on mood"""
        mood_score = mood_data['mood']
        stress_score = mood_data['stress']
        sentiment = mood_data['sentiment']
        
        suggestions = []
        
        # High stress suggestions
        if stress_score >= 7:
            suggestions.extend([
                {
                    "name": "Book Spa Treatment",
                    "cost": 0.15,
                    "description": "Relax with a professional massage",
                    "reason": "High stress detected - you need relaxation"
                },
                {
                    "name": "Order Comfort Food",
                    "cost": 0.06,
                    "description": "Get your favorite comfort meal",
                    "reason": "Comfort food can help reduce stress"
                }
            ])
        
        # Low mood suggestions
        if mood_score <= 4:
            suggestions.extend([
                {
                    "name": "Book Fun Activity",
                    "cost": 0.08,
                    "description": "Find an entertaining activity nearby",
                    "reason": "Low mood detected - let's find something fun"
                },
                {
                    "name": "Send Surprise Gift",
                    "cost": 0.12,
                    "description": "Send a surprise to someone you care about",
                    "reason": "Giving to others can boost your own mood"
                }
            ])
        
        # Positive mood suggestions
        if mood_score >= 8 and stress_score <= 3:
            suggestions.extend([
                {
                    "name": "Plan Adventure",
                    "cost": 0.1,
                    "description": "Book an exciting activity or experience",
                    "reason": "You're feeling great - perfect time for adventure!"
                },
                {
                    "name": "Treat Yourself",
                    "cost": 0.07,
                    "description": "Get something special you've been wanting",
                    "reason": "Celebrate your positive mood!"
                }
            ])
        
        return suggestions[:3]  # Return top 3 suggestions
    
    def get_action_summary(self) -> Dict:
        """Get action execution summary for other agents"""
        total_actions = len(st.session_state.action_history)
        recent_actions = len([a for a in st.session_state.action_history 
                            if datetime.strptime(a['timestamp'], "%Y-%m-%d %H:%M:%S") > datetime.now() - timedelta(days=7)])
        total_spent = sum(action['cost'] for action in st.session_state.action_history)
        
        return {
            "total_actions": total_actions,
            "recent_actions": recent_actions,
            "total_spent": total_spent,
            "current_balance": st.session_state.solana_balance,
            "most_used_category": self._get_most_used_category()
        }
    
    def _get_most_used_category(self) -> str:
        """Get the most frequently used action category"""
        if not st.session_state.action_history:
            return "None"
        
        # This is a simplified categorization based on action names
        categories = {}
        for action in st.session_state.action_history:
            name = action['action_name'].lower()
            if any(word in name for word in ['coffee', 'food', 'grocery', 'meal']):
                category = "Food & Delivery"
            elif any(word in name for word in ['ride', 'transit', 'parking']):
                category = "Transportation"
            elif any(word in name for word in ['spa', 'gym', 'movie', 'entertainment']):
                category = "Entertainment & Wellness"
            elif any(word in name for word in ['cleaning', 'handyman', 'bills']):
                category = "Services"
            else:
                category = "Other"
            
            categories[category] = categories.get(category, 0) + 1
        
        return max(categories.items(), key=lambda x: x[1])[0] if categories else "None"
