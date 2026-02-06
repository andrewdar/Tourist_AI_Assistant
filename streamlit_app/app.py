import sys
import os
import streamlit as st
from dotenv import load_dotenv
from google.api_core.exceptions import ResourceExhausted, ServiceUnavailable

# --------------------------------------------------
# Ensure project root is in Python path
# --------------------------------------------------
# We navigate up one level from 'streamlit_app' to 'graduate_project'
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

# --------------------------------------------------
# Load environment variables explicitly
# --------------------------------------------------
load_dotenv()

# Import backend after path setup and env load
from backend.chatbot import chat
from backend.config import PROJECT_ID

# --------------------------------------------------
# Streamlit Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Tourist Attractions Chatbot",
    page_icon="🌍",
    layout="centered",
)

# --------------------------------------------------
# Sidebar: Controls & Info
# --------------------------------------------------
with st.sidebar:
    st.header("⚙️ Settings")
    st.text(f"Project: {PROJECT_ID}")
    
    if st.button("🗑️ Clear Chat History", type="primary"):
        st.session_state.chat_history = []
        st.rerun()
        
    st.divider()
    st.markdown("""
    **capabilities:**
    - 🏛️ List attractions
    - 💰 Check ticket prices
    - ⭐ Compare ratings
    - 🌍 Info about cities
    """)

# --------------------------------------------------
# Main UI
# --------------------------------------------------
st.title("🌍 Tourist Attractions Bot")
st.caption("Powered by Vertex AI (Gemini) & BigQuery")

# --------------------------------------------------
# Session State Initialization
# --------------------------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --------------------------------------------------
# Render Chat History
# --------------------------------------------------
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------------------------
# User Input Handling
# --------------------------------------------------
user_input = st.chat_input("Ask about attractions, cities, or prices (e.g., 'Museums in Paris')")

if user_input:
    # 1. Display User Message
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 2. Generate Assistant Response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing database..."):
            try:
                response_text = chat(
                    user_message=user_input,
                    chat_history=st.session_state.chat_history,
                )
                st.markdown(response_text)
                
                # Append to history on success
                st.session_state.chat_history.append(
                    {"role": "assistant", "content": response_text}
                )

            except ResourceExhausted:
                error_msg = "⏳ **High Traffic:** The AI quota is temporarily exhausted. Please wait 10-20 seconds and try again."
                st.error(error_msg)
            except ServiceUnavailable:
                st.error("⚠️ Google Cloud Service is currently unavailable. Please check your connection.")
            except Exception as e:
                st.error(f"❌ An internal error occurred: {str(e)}")