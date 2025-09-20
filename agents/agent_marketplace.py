import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import json
from config import MARKETPLACE_AGENTS
from utils.llm_clients import llm_manager

class AgentMarketplace:
    """Agent Marketplace for renting specialized AI agents"""
    
    def __init__(self):
        self.name = "Agent Marketplace"
        self.icon = "🏪"
        
        # Initialize session state for marketplace
        if 'rented_agents' not in st.session_state:
            st.session_state.rented_agents = []
        if 'agent_interactions' not in st.session_state:
            st.session_state.agent_interactions = {}
        if 'marketplace_balance' not in st.session_state:
            st.session_state.marketplace_balance = 5.0  # Starting balance for demo
    
    def render_interface(self):
        """Render the Agent Marketplace interface"""
        st.header(f"{self.icon} {self.name}")
        st.write("Discover and rent specialized AI agents to enhance your life! Each agent is powered by the Internet of Agents.")
        
        # Display balance
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.metric(
                label="💰 Marketplace Balance", 
                value=f"{st.session_state.marketplace_balance:.3f} SOL",
                delta=None
            )
        
        # Tabs for different sections
        tab1, tab2, tab3, tab4 = st.tabs(["🛍️ Browse Agents", "⭐ My Rented Agents", "💬 Agent Interactions", "📊 Analytics"])
        
        with tab1:
            self._render_browse_agents()
        
        with tab2:
            self._render_rented_agents()
        
        with tab3:
            self._render_agent_interactions()
        
        with tab4:
            self._render_marketplace_analytics()
    
    def _render_browse_agents(self):
        """Render agent browsing interface"""
        st.subheader("Available Agents")
        st.write("Browse our collection of specialized AI agents. Each agent is rentable per interaction!")
        
        # Filter options
        col1, col2, col3 = st.columns(3)
        
        with col1:
            price_filter = st.selectbox("Price Range", ["All", "Under 0.01 SOL", "0.01-0.05 SOL", "0.05+ SOL"])
        
        with col2:
            category_filter = st.selectbox("Category", ["All", "Finance", "Health", "Productivity", "Entertainment", "Education"])
        
        with col3:
            sort_by = st.selectbox("Sort by", ["Name", "Price (Low to High)", "Price (High to Low)", "Popularity"])
        
        # Filter and sort agents
        filtered_agents = self._filter_agents(MARKETPLACE_AGENTS, price_filter, category_filter)
        sorted_agents = self._sort_agents(filtered_agents, sort_by)
        
        # Display agents in a grid
        cols = st.columns(2)
        
        for i, agent in enumerate(sorted_agents):
            with cols[i % 2]:
                with st.container():
                    # Agent card
                    st.markdown(f"""
                    <div style="border: 1px solid #ddd; border-radius: 10px; padding: 15px; margin: 10px 0; background-color: #f9f9f9;">
                        <h3>{agent['icon']} {agent['name']}</h3>
                        <p style="color: #666; font-size: 14px;">{agent['description']}</p>
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 10px;">
                            <span style="font-weight: bold; color: #2e7d32;">{agent['price']:.3f} SOL per use</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Action buttons
                    col_rent, col_try = st.columns(2)
                    
                    with col_rent:
                        if st.button(f"🔑 Rent {agent['name']}", key=f"rent_{agent['name']}", use_container_width=True):
                            self._rent_agent(agent)
                    
                    with col_try:
                        if st.button(f"👁️ Preview", key=f"preview_{agent['name']}", use_container_width=True):
                            self._preview_agent(agent)
        
        # Add custom agent creation
        st.subheader("🛠️ Create Custom Agent")
        with st.expander("Create Your Own Agent"):
            self._render_custom_agent_creator()
    
    def _render_rented_agents(self):
        """Render rented agents management"""
        st.subheader("My Rented Agents")
        
        if not st.session_state.rented_agents:
            st.info("You haven't rented any agents yet. Browse the marketplace to get started! 🛍️")
            return
        
        # Display rented agents
        for agent in st.session_state.rented_agents:
            with st.container():
                col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
                
                with col1:
                    st.write(f"{agent['icon']} **{agent['name']}**")
                    st.caption(agent['description'])
                
                with col2:
                    st.write(f"💰 {agent['price']:.3f} SOL/use")
                    st.caption(f"Used {agent['usage_count']} times")
                
                with col3:
                    st.write(f"📅 Rented: {agent['rental_date'][:10]}")
                    
                    # Calculate rental duration
                    rental_date = datetime.strptime(agent['rental_date'], "%Y-%m-%d %H:%M:%S")
                    duration = datetime.now() - rental_date
                    st.caption(f"{duration.days} days ago")
                
                with col4:
                    if st.button("💬 Use Agent", key=f"use_{agent['name']}_{agent['rental_id']}"):
                        self._use_agent(agent)
                    
                    if st.button("🗑️ Remove", key=f"remove_{agent['name']}_{agent['rental_id']}"):
                        self._remove_rented_agent(agent['rental_id'])
                        st.rerun()
                
                st.divider()
        
        # Usage statistics
        if st.session_state.rented_agents:
            st.subheader("📊 Usage Statistics")
            
            total_agents = len(st.session_state.rented_agents)
            total_usage = sum(agent['usage_count'] for agent in st.session_state.rented_agents)
            total_spent = sum(agent['usage_count'] * agent['price'] for agent in st.session_state.rented_agents)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Rented Agents", total_agents)
            
            with col2:
                st.metric("Total Interactions", total_usage)
            
            with col3:
                st.metric("Total Spent", f"{total_spent:.3f} SOL")
    
    def _render_agent_interactions(self):
        """Render agent interaction interface"""
        st.subheader("Agent Interactions")
        
        if not st.session_state.rented_agents:
            st.info("Rent some agents first to start interacting with them! 🤖")
            return
        
        # Select agent to interact with
        agent_names = [f"{agent['icon']} {agent['name']}" for agent in st.session_state.rented_agents]
        selected_agent_display = st.selectbox("Choose an agent to interact with:", agent_names)
        
        if selected_agent_display:
            # Find the selected agent
            selected_agent = None
            for agent in st.session_state.rented_agents:
                if f"{agent['icon']} {agent['name']}" == selected_agent_display:
                    selected_agent = agent
                    break
            
            if selected_agent:
                agent_key = f"{selected_agent['name']}_{selected_agent['rental_id']}"
                
                # Initialize conversation history for this agent
                if agent_key not in st.session_state.agent_interactions:
                    st.session_state.agent_interactions[agent_key] = []
                
                # Display conversation history
                st.subheader(f"💬 Conversation with {selected_agent['name']}")
                
                conversation = st.session_state.agent_interactions[agent_key]
                if conversation:
                    for message in conversation:
                        if message["role"] == "user":
                            st.chat_message("user").write(message["content"])
                        else:
                            st.chat_message("assistant").write(message["content"])
                
                # Chat input
                user_input = st.chat_input(f"Ask {selected_agent['name']} something...")
                
                if user_input:
                    # Check balance
                    if st.session_state.marketplace_balance >= selected_agent['price']:
                        # Add user message
                        st.session_state.agent_interactions[agent_key].append({
                            "role": "user",
                            "content": user_input
                        })
                        
                        # Generate agent response
                        with st.spinner(f"{selected_agent['name']} is thinking..."):
                            response = self._generate_agent_response(selected_agent, user_input)
                        
                        # Add agent response
                        st.session_state.agent_interactions[agent_key].append({
                            "role": "assistant",
                            "content": response
                        })
                        
                        # Deduct cost and update usage
                        st.session_state.marketplace_balance -= selected_agent['price']
                        selected_agent['usage_count'] += 1
                        
                        st.success(f"Interaction complete! Cost: {selected_agent['price']:.3f} SOL")
                        st.rerun()
                    else:
                        st.error(f"Insufficient balance! Need {selected_agent['price']:.3f} SOL")
                
                # Clear conversation button
                if conversation:
                    if st.button(f"🔄 Clear conversation with {selected_agent['name']}"):
                        st.session_state.agent_interactions[agent_key] = []
                        st.rerun()
    
    def _render_marketplace_analytics(self):
        """Render marketplace analytics and insights"""
        st.subheader("Marketplace Analytics")
        
        if not st.session_state.rented_agents:
            st.info("Start using agents to see analytics! 📊")
            return
        
        # Overall statistics
        st.subheader("📈 Overall Statistics")
        
        total_agents_rented = len(st.session_state.rented_agents)
        total_interactions = sum(agent['usage_count'] for agent in st.session_state.rented_agents)
        total_spent_marketplace = sum(agent['usage_count'] * agent['price'] for agent in st.session_state.rented_agents)
        avg_cost_per_interaction = total_spent_marketplace / total_interactions if total_interactions > 0 else 0
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Agents Rented", total_agents_rented)
        
        with col2:
            st.metric("Total Interactions", total_interactions)
        
        with col3:
            st.metric("Total Spent", f"{total_spent_marketplace:.3f} SOL")
        
        with col4:
            st.metric("Avg Cost/Interaction", f"{avg_cost_per_interaction:.4f} SOL")
        
        # Usage by agent
        if st.session_state.rented_agents:
            st.subheader("📊 Usage by Agent")
            
            agent_usage_data = []
            for agent in st.session_state.rented_agents:
                agent_usage_data.append({
                    "Agent": agent['name'],
                    "Usage Count": agent['usage_count'],
                    "Total Spent": agent['usage_count'] * agent['price'],
                    "Price per Use": agent['price']
                })
            
            usage_df = pd.DataFrame(agent_usage_data)
            
            # Bar chart of usage
            st.bar_chart(usage_df.set_index('Agent')['Usage Count'])
            
            # Detailed table
            st.subheader("📋 Detailed Usage Table")
            st.dataframe(usage_df, use_container_width=True)
        
        # Recommendations
        st.subheader("💡 Personalized Recommendations")
        
        if st.button("Get Agent Recommendations"):
            recommendations = self._get_agent_recommendations()
            
            st.write("Based on your usage patterns, here are some agents you might find useful:")
            
            for rec in recommendations:
                st.write(f"• **{rec['name']}** - {rec['reason']}")
    
    def _render_custom_agent_creator(self):
        """Render custom agent creation interface"""
        st.write("Create a specialized agent tailored to your unique needs!")
        
        with st.form("custom_agent_form"):
            agent_name = st.text_input("Agent Name", placeholder="e.g., 'My Personal Trainer'")
            agent_description = st.text_area("Agent Description", placeholder="Describe what this agent should help you with...")
            
            col1, col2 = st.columns(2)
            with col1:
                agent_expertise = st.selectbox(
                    "Primary Expertise",
                    ["Finance", "Health & Fitness", "Education", "Productivity", "Entertainment", "Lifestyle", "Business", "Creative"]
                )
            
            with col2:
                pricing_model = st.selectbox("Pricing Model", ["Per Use", "Daily", "Weekly", "Monthly"])
            
            suggested_price = st.number_input("Suggested Price (SOL)", min_value=0.001, max_value=1.0, value=0.02)
            
            special_instructions = st.text_area(
                "Special Instructions",
                placeholder="Any specific behaviors, knowledge, or capabilities this agent should have..."
            )
            
            submitted = st.form_submit_button("Create Custom Agent")
            
            if submitted and agent_name and agent_description:
                # Create custom agent
                custom_agent = {
                    "name": agent_name,
                    "icon": "🤖",  # Default icon for custom agents
                    "description": agent_description,
                    "price": suggested_price,
                    "expertise": agent_expertise,
                    "pricing_model": pricing_model,
                    "special_instructions": special_instructions,
                    "is_custom": True,
                    "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                
                # Auto-rent the custom agent
                self._rent_agent(custom_agent)
                
                st.success(f"Custom agent '{agent_name}' created and rented successfully! 🎉")
                st.balloons()
                st.rerun()
    
    def _filter_agents(self, agents: List[Dict], price_filter: str, category_filter: str) -> List[Dict]:
        """Filter agents based on criteria"""
        filtered = agents.copy()
        
        # Price filtering
        if price_filter == "Under 0.01 SOL":
            filtered = [a for a in filtered if a['price'] < 0.01]
        elif price_filter == "0.01-0.05 SOL":
            filtered = [a for a in filtered if 0.01 <= a['price'] <= 0.05]
        elif price_filter == "0.05+ SOL":
            filtered = [a for a in filtered if a['price'] > 0.05]
        
        # Category filtering (simplified)
        if category_filter != "All":
            category_keywords = {
                "Finance": ["finance", "money", "investment"],
                "Health": ["health", "fitness", "wellness"],
                "Productivity": ["study", "planner", "task"],
                "Entertainment": ["event", "travel", "fun"],
                "Education": ["study", "learning", "tutor"]
            }
            
            keywords = category_keywords.get(category_filter, [])
            if keywords:
                filtered = [a for a in filtered if any(keyword in a['name'].lower() or keyword in a['description'].lower() for keyword in keywords)]
        
        return filtered
    
    def _sort_agents(self, agents: List[Dict], sort_by: str) -> List[Dict]:
        """Sort agents based on criteria"""
        if sort_by == "Name":
            return sorted(agents, key=lambda x: x['name'])
        elif sort_by == "Price (Low to High)":
            return sorted(agents, key=lambda x: x['price'])
        elif sort_by == "Price (High to Low)":
            return sorted(agents, key=lambda x: x['price'], reverse=True)
        elif sort_by == "Popularity":
            # For demo, randomize as "popularity"
            import random
            return sorted(agents, key=lambda x: random.random())
        
        return agents
    
    def _rent_agent(self, agent: Dict):
        """Rent an agent"""
        # Create rental record
        rental_record = {
            "rental_id": f"rental_{len(st.session_state.rented_agents) + 1}",
            "name": agent['name'],
            "icon": agent['icon'],
            "description": agent['description'],
            "price": agent['price'],
            "rental_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "usage_count": 0,
            "is_custom": agent.get('is_custom', False)
        }
        
        # Add custom agent fields if applicable
        if agent.get('is_custom'):
            rental_record.update({
                "expertise": agent.get('expertise'),
                "special_instructions": agent.get('special_instructions'),
                "pricing_model": agent.get('pricing_model')
            })
        
        st.session_state.rented_agents.append(rental_record)
        
        st.success(f"Successfully rented {agent['name']}! 🎉")
        st.info(f"You can now interact with {agent['name']} in the 'Agent Interactions' tab.")
    
    def _preview_agent(self, agent: Dict):
        """Show agent preview"""
        st.modal(f"Preview: {agent['name']}")
        with st.expander(f"{agent['icon']} {agent['name']} Preview", expanded=True):
            st.write(f"**Description:** {agent['description']}")
            st.write(f"**Price:** {agent['price']:.3f} SOL per interaction")
            
            # Generate a sample interaction
            sample_prompt = f"Give me a brief introduction of what you can help with as a {agent['name']}."
            
            with st.spinner("Generating preview..."):
                preview_response = self._generate_agent_response(agent, sample_prompt, is_preview=True)
            
            st.write("**Sample Interaction:**")
            st.chat_message("user").write(sample_prompt)
            st.chat_message("assistant").write(preview_response)
    
    def _use_agent(self, agent: Dict):
        """Quick use agent button"""
        st.info(f"Go to 'Agent Interactions' tab to chat with {agent['name']}!")
    
    def _remove_rented_agent(self, rental_id: str):
        """Remove a rented agent"""
        st.session_state.rented_agents = [
            agent for agent in st.session_state.rented_agents 
            if agent['rental_id'] != rental_id
        ]
        
        # Also remove conversation history
        agent_keys_to_remove = [
            key for key in st.session_state.agent_interactions.keys()
            if key.endswith(rental_id)
        ]
        for key in agent_keys_to_remove:
            del st.session_state.agent_interactions[key]
    
    def _generate_agent_response(self, agent: Dict, user_input: str, is_preview: bool = False) -> str:
        """Generate response from a specialized agent"""
        
        # Create specialized prompt based on agent type
        agent_persona = self._get_agent_persona(agent)
        
        prompt = f"""
        You are {agent['name']}, a specialized AI agent. {agent_persona}
        
        Agent Description: {agent['description']}
        
        User Query: {user_input}
        
        Respond in character as this specialized agent. Be helpful, knowledgeable in your domain, and maintain your unique personality.
        Keep responses conversational and practical.
        """
        
        # Add custom instructions if it's a custom agent
        if agent.get('is_custom') and agent.get('special_instructions'):
            prompt += f"\n\nSpecial Instructions: {agent['special_instructions']}"
        
        # Use Groq for response generation
        messages = [{"role": "user", "content": prompt}]
        response = llm_manager.chat_with_groq(messages)
        
        return response
    
    def _get_agent_persona(self, agent: Dict) -> str:
        """Get agent persona based on agent type"""
        agent_name = agent['name'].lower()
        
        if 'finance' in agent_name:
            return "You are a knowledgeable financial advisor who helps with budgeting, investments, and financial planning. You're practical and data-driven."
        elif 'health' in agent_name or 'fitness' in agent_name:
            return "You are an enthusiastic health and fitness coach who motivates people to achieve their wellness goals. You're supportive and encouraging."
        elif 'study' in agent_name or 'education' in agent_name:
            return "You are a patient and knowledgeable tutor who helps students learn effectively. You break down complex topics into understandable parts."
        elif 'event' in agent_name or 'planner' in agent_name:
            return "You are a creative and organized event planner who helps people create memorable experiences. You're detail-oriented and fun."
        elif 'travel' in agent_name:
            return "You are an experienced travel guide who knows the best destinations, tips, and tricks for amazing trips. You're adventurous and well-traveled."
        elif 'meal' in agent_name or 'nutrition' in agent_name:
            return "You are a nutritionist and meal planning expert who helps people eat healthily and deliciously. You're health-conscious and creative with recipes."
        else:
            return f"You are a helpful specialist in your field. You're knowledgeable, friendly, and always eager to help users achieve their goals."
    
    def _get_agent_recommendations(self) -> List[Dict]:
        """Get personalized agent recommendations"""
        # Analyze user's current agents and usage patterns
        current_categories = set()
        high_usage_agents = []
        
        for agent in st.session_state.rented_agents:
            if agent['usage_count'] > 3:  # High usage threshold
                high_usage_agents.append(agent['name'])
            
            # Simple categorization
            name = agent['name'].lower()
            if 'finance' in name:
                current_categories.add('finance')
            elif 'health' in name:
                current_categories.add('health')
            elif 'study' in name:
                current_categories.add('education')
        
        recommendations = []
        
        # Recommend complementary agents
        if 'finance' in current_categories:
            recommendations.append({
                "name": "Investment Tracker",
                "reason": "Since you use financial agents, this could help track your investments"
            })
        
        if 'health' in current_categories:
            recommendations.append({
                "name": "Meal Planner",
                "reason": "Complement your health focus with nutrition planning"
            })
        
        if 'education' in current_categories:
            recommendations.append({
                "name": "Career Advisor",
                "reason": "Build on your learning with career guidance"
            })
        
        # Default recommendations if no specific patterns
        if not recommendations:
            recommendations = [
                {"name": "Personal Productivity Assistant", "reason": "Great for organizing daily tasks and goals"},
                {"name": "Mindfulness Coach", "reason": "Perfect for stress management and mental well-being"},
                {"name": "Finance Advisor", "reason": "Essential for managing personal finances"}
            ]
        
        return recommendations[:3]  # Return top 3 recommendations
