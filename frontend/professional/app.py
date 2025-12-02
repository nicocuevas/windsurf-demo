import streamlit as st
import pandas as pd
import plotly.express as px
import requests
from datetime import datetime, timedelta
import random
from streamlit_option_menu import option_menu

# Set page config
st.set_page_config(
    page_title="Professional Dashboard",
    page_icon="👨‍⚕️",
    layout="wide"
)

# Sample data generation functions
def generate_sample_users():
    return [
        {"id": 1, "name": "Alex Johnson", "age": 12, "last_active": "2025-12-02 14:30:00", "status": "Active"},
        {"id": 2, "name": "Taylor Smith", "age": 10, "last_active": "2025-12-01 09:15:00", "status": "Needs Attention"},
        {"id": 3, "name": "Jordan Lee", "age": 14, "last_active": "2025-11-30 16:45:00", "status": "Active"},
        {"id": 4, "name": "Casey Kim", "age": 11, "last_active": "2025-11-29 11:20:00", "status": "Inactive"},
    ]

def generate_emotion_data():
    emotions = ["Happy", "Sad", "Anxious", "Calm", "Frustrated", "Excited"]
    data = []
    for i in range(30):
        date = (datetime.now() - timedelta(days=29-i)).strftime("%Y-%m-%d")
        for emotion in emotions:
            data.append({
                "date": date,
                "emotion": emotion,
                "count": random.randint(0, 10)
            })
    return pd.DataFrame(data)

# Initialize session state
if 'selected_user' not in st.session_state:
    st.session_state.selected_user = None

# Sidebar navigation
with st.sidebar:
    st.title("👨‍⚕️ Professional Dashboard")
    
    # User selection
    users = generate_sample_users()
    user_options = [f"{user['name']} (ID: {user['id']})" for user in users]
    selected_user = st.selectbox("Select User", user_options, index=0)
    
    # Get the selected user ID
    selected_user_id = int(selected_user.split("ID: ")[1].strip(")"))
    st.session_state.selected_user = next((u for u in users if u["id"] == selected_user_id), None)
    
    st.divider()
    
    # Navigation
    menu = option_menu(
        menu_title=None,
        options=["Overview", "Emotion Tracking", "Interactions", "Settings"],
        icons=["house", "graph-up", "chat-dots", "gear"],
        default_index=0,
        orientation="vertical"
    )

# Main content
def show_overview():
    st.header("👤 User Overview")
    
    if st.session_state.selected_user:
        user = st.session_state.selected_user
        
        # User info cards
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Name", user["name"])
        with col2:
            st.metric("Age", user["age"])
        with col3:
            st.metric("Status", user["status"])
        
        # Recent activity
        st.subheader("📊 Recent Activity")
        
        # Emotion trends
        st.write("### Emotion Trends (Last 30 days)")
        emotion_df = generate_emotion_data()
        fig = px.line(emotion_df, x="date", y="count", color="emotion", 
                     title="Emotion Frequency Over Time")
        st.plotly_chart(fig, use_container_width=True)
        
        # Recent interactions
        st.write("### Recent Interactions")
        interactions = [
            {"date": "2025-12-02 14:30:00", "type": "Emotion Log", "details": "Expressed happiness while playing"},
            {"date": "2025-12-02 10:15:00", "type": "System Alert", "details": "User requested help with a task"},
            {"date": "2025-12-01 16:45:00", "type": "Scheduled Check-in", "details": "Completed daily activities"},
        ]
        
        for interaction in interactions:
            with st.expander(f"{interaction['date']} - {interaction['type']}"):
                st.write(interaction['details'])
                if st.button("View Details", key=f"view_{interaction['date']}"):
                    st.session_state.current_interaction = interaction


def show_emotion_tracking():
    st.header("😊 Emotion Tracking")
    
    # Emotion distribution
    st.write("### Emotion Distribution")
    emotion_data = {
        "Emotion": ["Happy", "Sad", "Anxious", "Calm", "Frustrated", "Excited"],
        "Count": [45, 12, 23, 38, 15, 27]
    }
    emotion_df = pd.DataFrame(emotion_data)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = px.pie(emotion_df, values='Count', names='Emotion', 
                     title='Emotion Distribution (Last 30 days)')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.write("### Emotion Insights")
        st.write("""
        - 😊 **Most frequent emotion**: Happy (45%)
        - 😢 **Common triggers**: Transitions, loud noises
        - 🎯 **Improvement areas**: Managing frustration
        - 💡 **Recommendation**: Continue with current support strategies
        """)
    
    # Time-based emotion tracking
    st.write("### Time-based Emotion Tracking")
    time_data = {
        "Time of Day": ["Morning", "Afternoon", "Evening", "Night"],
        "Happy": [0.6, 0.7, 0.5, 0.3],
        "Anxious": [0.2, 0.1, 0.3, 0.4],
        "Calm": [0.5, 0.6, 0.7, 0.8]
    }
    time_df = pd.DataFrame(time_data)
    fig = px.bar(time_df, x='Time of Day', y=['Happy', 'Anxious', 'Calm'],
                barmode='group', title='Emotions by Time of Day')
    st.plotly_chart(fig, use_container_width=True)


def show_interactions():
    st.header("💬 Interactions")
    
    # Chat interface
    st.write("### Chat with User")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! How can I assist you with Alex today?"}
        ]
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Type a message..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate assistant response (placeholder for now)
        with st.chat_message("assistant"):
            response = f"I understand you're asking about Alex. In a full implementation, this would connect to the backend to provide specific information about the user's interactions and status."
            st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Suggested actions
    st.write("### Suggested Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Review Recent Alerts"):
            st.session_state.messages.append({"role": "assistant", "content": "Here are the recent alerts for Alex..."})
            st.experimental_rerun()
    
    with col2:
        if st.button("View Activity Summary"):
            st.session_state.messages.append({"role": "assistant", "content": "Here's a summary of Alex's recent activities..."})
            st.experimental_rerun()
    
    with col3:
        if st.button("Generate Report"):
            st.session_state.messages.append({"role": "assistant", "content": "I've generated a progress report for Alex. Would you like me to email it to you?"})
            st.experimental_rerun()


def show_settings():
    st.header("⚙️ Settings")
    
    st.write("### Notification Preferences")
    email_notifications = st.checkbox("Email Notifications", value=True)
    push_notifications = st.checkbox("Push Notifications", value=True)
    
    st.write("### Alert Thresholds")
    high_alert = st.slider("High Alert Threshold", 1, 10, 8)
    medium_alert = st.slider("Medium Alert Threshold", 1, 10, 5)
    
    st.write("### Data Export")
    if st.button("Export User Data"):
        st.success("Data export started. You'll receive an email when it's ready.")
    
    st.write("### About")
    st.write("Autism Companion Professional Dashboard v1.0.0")
    st.write("© 2025 Autism Companion. All rights reserved.")

# Router
if menu == "Overview":
    show_overview()
elif menu == "Emotion Tracking":
    show_emotion_tracking()
elif menu == "Interactions":
    show_interactions()
elif menu == "Settings":
    show_settings()

# Add some custom CSS
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #f0f2f6;
        border-radius: 4px 4px 0 0;
        gap: 1rem;
        padding: 0.5rem 1rem;
    }
    .stTabs [aria-selected="true"] {
        background-color: #e6f7ff;
    }
</style>
""", unsafe_allow_html=True)
