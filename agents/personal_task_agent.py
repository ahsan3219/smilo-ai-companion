import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List
import json
from utils.llm_clients import llm_manager

class PersonalTaskAgent:
    """Personal Task Agent for managing schedules, reminders, and productivity"""
    
    def __init__(self):
        self.name = "Personal Task Agent"
        self.icon = "📅"
        
        # Initialize session state for tasks
        if 'tasks' not in st.session_state:
            st.session_state.tasks = []
        if 'reminders' not in st.session_state:
            st.session_state.reminders = []
    
    def render_interface(self):
        """Render the Personal Task Agent interface"""
        st.header(f"{self.icon} {self.name}")
        st.write("I help you organize schedules, manage tasks, and stay productive!")
        
        # Tabs for different functionalities
        tab1, tab2, tab3, tab4 = st.tabs(["📋 Tasks", "⏰ Reminders", "📊 Analytics", "🤖 AI Assistant"])
        
        with tab1:
            self._render_task_manager()
        
        with tab2:
            self._render_reminders()
        
        with tab3:
            self._render_analytics()
        
        with tab4:
            self._render_ai_assistant()
    
    def _render_task_manager(self):
        """Render task management interface"""
        st.subheader("Task Management")
        
        # Add new task
        with st.form("add_task_form"):
            col1, col2, col3 = st.columns([3, 2, 1])
            
            with col1:
                task_title = st.text_input("Task Title", placeholder="Enter task description...")
            
            with col2:
                due_date = st.date_input("Due Date", value=datetime.now().date())
            
            with col3:
                priority = st.selectbox("Priority", ["High", "Medium", "Low"])
            
            submitted = st.form_submit_button("Add Task")
            
            if submitted and task_title:
                new_task = {
                    "id": len(st.session_state.tasks) + 1,
                    "title": task_title,
                    "due_date": due_date.strftime("%Y-%m-%d"),
                    "priority": priority,
                    "completed": False,
                    "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
                }
                st.session_state.tasks.append(new_task)
                st.success("Task added successfully! 🎉")
                st.rerun()
        
        # Display existing tasks
        if st.session_state.tasks:
            st.subheader("Your Tasks")
            
            # Filter options
            col1, col2 = st.columns(2)
            with col1:
                filter_status = st.selectbox("Filter by Status", ["All", "Pending", "Completed"])
            with col2:
                filter_priority = st.selectbox("Filter by Priority", ["All", "High", "Medium", "Low"])
            
            # Filter tasks
            filtered_tasks = self._filter_tasks(filter_status, filter_priority)
            
            # Display tasks
            for i, task in enumerate(filtered_tasks):
                with st.container():
                    col1, col2, col3, col4, col5 = st.columns([0.5, 3, 1.5, 1, 1])
                    
                    with col1:
                        completed = st.checkbox("", value=task["completed"], key=f"task_{task['id']}")
                        if completed != task["completed"]:
                            self._toggle_task_completion(task["id"])
                    
                    with col2:
                        style = "text-decoration: line-through; opacity: 0.6;" if task["completed"] else ""
                        st.markdown(f"<span style='{style}'>{task['title']}</span>", unsafe_allow_html=True)
                    
                    with col3:
                        st.write(f"Due: {task['due_date']}")
                    
                    with col4:
                        priority_color = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
                        st.write(f"{priority_color.get(task['priority'], '⚪')} {task['priority']}")
                    
                    with col5:
                        if st.button("🗑️", key=f"delete_{task['id']}", help="Delete task"):
                            self._delete_task(task["id"])
                            st.rerun()
                    
                    st.divider()
        else:
            st.info("No tasks yet. Add your first task above! 📝")
    
    def _render_reminders(self):
        """Render reminders interface"""
        st.subheader("Reminders & Notifications")
        
        # Add new reminder
        with st.form("add_reminder_form"):
            col1, col2 = st.columns([3, 2])
            
            with col1:
                reminder_text = st.text_input("Reminder", placeholder="What should I remind you about?")
            
            with col2:
                reminder_time = st.time_input("Time", value=datetime.now().time())
            
            reminder_date = st.date_input("Date", value=datetime.now().date())
            
            submitted = st.form_submit_button("Set Reminder")
            
            if submitted and reminder_text:
                new_reminder = {
                    "id": len(st.session_state.reminders) + 1,
                    "text": reminder_text,
                    "datetime": f"{reminder_date} {reminder_time}",
                    "active": True,
                    "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
                }
                st.session_state.reminders.append(new_reminder)
                st.success("Reminder set! ⏰")
                st.rerun()
        
        # Display reminders
        if st.session_state.reminders:
            st.subheader("Active Reminders")
            for reminder in st.session_state.reminders:
                if reminder["active"]:
                    col1, col2, col3 = st.columns([3, 2, 1])
                    
                    with col1:
                        st.write(f"📢 {reminder['text']}")
                    
                    with col2:
                        st.write(f"⏰ {reminder['datetime']}")
                    
                    with col3:
                        if st.button("✅", key=f"complete_reminder_{reminder['id']}", help="Mark as done"):
                            reminder["active"] = False
                            st.success("Reminder completed!")
                            st.rerun()
        else:
            st.info("No active reminders. Set one above! ⏰")
    
    def _render_analytics(self):
        """Render productivity analytics"""
        st.subheader("Productivity Analytics")
        
        if not st.session_state.tasks:
            st.info("Complete some tasks to see your productivity analytics! 📊")
            return
        
        # Calculate metrics
        total_tasks = len(st.session_state.tasks)
        completed_tasks = len([t for t in st.session_state.tasks if t["completed"]])
        completion_rate = (completed_tasks / total_tasks) * 100 if total_tasks > 0 else 0
        
        # Display metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Tasks", total_tasks)
        
        with col2:
            st.metric("Completed", completed_tasks)
        
        with col3:
            st.metric("Completion Rate", f"{completion_rate:.1f}%")
        
        # Priority breakdown
        if st.session_state.tasks:
            priority_counts = {}
            for task in st.session_state.tasks:
                priority = task["priority"]
                priority_counts[priority] = priority_counts.get(priority, 0) + 1
            
            st.subheader("Tasks by Priority")
            priority_df = pd.DataFrame(list(priority_counts.items()), columns=["Priority", "Count"])
            st.bar_chart(priority_df.set_index("Priority"))
    
    def _render_ai_assistant(self):
        """Render AI-powered task assistant"""
        st.subheader("AI Task Assistant")
        st.write("Let me help you optimize your productivity! 🤖")
        
        # Get task suggestions
        if st.button("🔮 Get Task Suggestions"):
            context = f"Current tasks: {len(st.session_state.tasks)}, Completed: {len([t for t in st.session_state.tasks if t['completed']])}"
            
            with st.spinner("Analyzing your productivity patterns..."):
                suggestions = llm_manager.generate_task_suggestions(context)
                
                st.subheader("AI Suggestions:")
                for i, suggestion in enumerate(suggestions, 1):
                    st.write(f"{i}. {suggestion}")
        
        # Smart task organization
        if st.button("🧠 Smart Task Organization") and st.session_state.tasks:
            with st.spinner("Reorganizing your tasks..."):
                # Create context for AI
                tasks_context = "\n".join([f"- {task['title']} (Priority: {task['priority']}, Due: {task['due_date']})" 
                                         for task in st.session_state.tasks if not task['completed']])
                
                prompt = f"""
                Help reorganize these tasks for better productivity:
                {tasks_context}
                
                Provide a brief productivity tip and suggest the best order to tackle these tasks.
                """
                
                response = llm_manager.chat_with_groq([{"role": "user", "content": prompt}])
                
                st.subheader("AI Productivity Advice:")
                st.write(response)
    
    def _filter_tasks(self, status_filter: str, priority_filter: str) -> List[Dict]:
        """Filter tasks based on status and priority"""
        filtered = st.session_state.tasks
        
        if status_filter == "Pending":
            filtered = [t for t in filtered if not t["completed"]]
        elif status_filter == "Completed":
            filtered = [t for t in filtered if t["completed"]]
        
        if priority_filter != "All":
            filtered = [t for t in filtered if t["priority"] == priority_filter]
        
        return filtered
    
    def _toggle_task_completion(self, task_id: int):
        """Toggle task completion status"""
        for task in st.session_state.tasks:
            if task["id"] == task_id:
                task["completed"] = not task["completed"]
                break
    
    def _delete_task(self, task_id: int):
        """Delete a task"""
        st.session_state.tasks = [t for t in st.session_state.tasks if t["id"] != task_id]
    
    def get_task_summary(self) -> Dict:
        """Get summary of current tasks for other agents"""
        total_tasks = len(st.session_state.tasks)
        pending_tasks = len([t for t in st.session_state.tasks if not t["completed"]])
        high_priority = len([t for t in st.session_state.tasks if t["priority"] == "High" and not t["completed"]])
        
        return {
            "total_tasks": total_tasks,
            "pending_tasks": pending_tasks,
            "high_priority_tasks": high_priority,
            "completion_rate": ((total_tasks - pending_tasks) / total_tasks * 100) if total_tasks > 0 else 0
        }
