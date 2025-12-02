import streamlit as st
import requests
from PIL import Image
import io
import base64
import os

# Set page config
st.set_page_config(
    page_title="Autism Companion",
    page_icon="🤝",
    layout="wide"
)

# Simple CSS for better UI
st.markdown("""
<style>
    .pictogram {
        padding: 10px;
        text-align: center;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin: 5px;
        cursor: pointer;
        transition: all 0.3s;
    }
    .pictogram:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .pictogram img {
        max-width: 100px;
        max-height: 100px;
    }
</style>
""", unsafe_allow_html=True)

# Sample pictograms (in a real app, these would be actual image files)
PICTOGRAMS = {
    "Hungry": "🍽️",
    "Thirsty": "🥤",
    "Happy": "😊",
    "Sad": "😢",
    "Tired": "😴",
    "Play": "🎮",
    "Bathroom": "🚽",
    "Help": "🆘"
}

def main():
    st.title("🤝 Autism Companion")
    
    # Sidebar for settings
    with st.sidebar:
        st.header("Settings")
        backend_url = st.text_input("Backend URL", "http://localhost:8000")
        
    # Main content
    st.subheader("How are you feeling today?")
    
    # Display pictograms in a grid
    cols = st.columns(4)
    for i, (emotion, emoji) in enumerate(PICTOGRAMS.items()):
        with cols[i % 4]:
            if st.button(
                f"{emoji}\n\n{emotion}",
                key=f"picto_{emotion}",
                use_container_width=True,
                help=f"Select {emotion}"
            ):
                st.session_state.selected_emotion = emotion
                st.session_state.selected_emoji = emoji
    
    # Display selected emotion
    if 'selected_emotion' in st.session_state:
        st.success(f"You selected: {st.session_state.selected_emoji} {st.session_state.selected_emotion}")
        
        # Here you would typically send this to your backend
        if st.button("Tell me more about this feeling"):
            with st.spinner("Thinking..."):
                try:
                    # This is where you would call your backend API
                    # response = requests.get(f"{backend_url}/api/query", params={"query": st.session_state.selected_emotion})
                    # result = response.json()
                    
                    # For now, we'll use a placeholder response
                    result = {
                        "response": f"I understand you're feeling {st.session_state.selected_emotion.lower()}. "
                                   f"Would you like to talk more about this?",
                        "suggestions": ["Yes", "No", "I need help"]
                    }
                    
                    st.write(result["response"])
                    
                    # Show suggested responses
                    st.write("\nYou can say:")
                    for suggestion in result.get("suggestions", []):
                        if st.button(suggestion, key=f"sugg_{suggestion}"):
                            st.write(f"You said: {suggestion}")
                            
                except Exception as e:
                    st.error(f"Error communicating with the server: {str(e)}")
    
    # Add a simple chat interface
    st.divider()
    st.subheader("Chat with your companion")
    
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! I'm your companion. How can I help you today?"}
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
            response = f"I heard you say: {prompt}. This is a placeholder response. In the full implementation, this would connect to the backend AI."
            st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    main()
