"""
Streamlit UI for Dumroo Admin AI

This module provides a web-based interface for interacting with the Dumroo Admin AI system.
"""

import os
import streamlit as st
import pandas as pd
from dotenv import load_dotenv
from datetime import datetime

# Import application components using relative imports
import os
import sys

# Add the project root to the Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Now import the application components
from src.dumroo_admin_ai.data_handler import load_student_data, filter_data_by_role
from src.dumroo_admin_ai.rbac import get_user_role, check_access
from src.dumroo_admin_ai.query_processor import answer_query_with_rbac

# Load environment variables
load_dotenv()

# Set page config
st.set_page_config(
    page_title="Dumroo Admin AI",
    page_icon="📊",
    layout="wide"
)

def initialize_session_state():
    """Initialize session state variables."""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'username' not in st.session_state:
        st.session_state.username = ""
    
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False

def login():
    """Render the login form."""
    st.title("🔒 Dumroo Admin AI - Login")
    
    with st.form("login_form"):
        username = st.text_input("Username")
        submitted = st.form_submit_button("Login")
        
        if submitted and username:
            user_role = get_user_role(username)
            if user_role:
                st.session_state.authenticated = True
                st.session_state.username = username
                st.session_state.user_role = user_role
                st.rerun()
            else:
                st.error("Invalid username. Please try again.")

def main_app():
    """Main application interface after login."""
    st.title("📊 Dumroo Admin AI")
    
    # Display user info
    col1, col2 = st.columns([4, 1])
    with col1:
        st.markdown(f"**Welcome, {st.session_state.username}**")
    with col2:
        if st.button("Logout"):
            st.session_state.authenticated = False
            st.session_state.username = ""
            st.rerun()
    
    # Load data
    data_path = os.path.join(os.path.dirname(__file__), "..", "data", "students_data.csv")
    df = load_student_data(data_path)
    
    # Filter data based on user role
    filtered_df = filter_data_by_role(df, st.session_state.user_role)
    
    # Display data summary
    st.sidebar.header("Data Summary")
    st.sidebar.metric("Total Students", len(filtered_df))
    
    if 'grade' in st.session_state.user_role:
        st.sidebar.metric("Grade", st.session_state.user_role['grade'])
    
    if 'class' in st.session_state.user_role:
        st.sidebar.metric("Class", st.session_state.user_role['class'])
    
    if 'region' in st.session_state.user_role:
        st.sidebar.metric("Region", st.session_state.user_role['region'])
    
    # Chat interface
    st.header("Ask a question")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask about student data..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = answer_query_with_rbac(
                    df=df,
                    user_role=st.session_state.user_role,
                    query=prompt,
                    openai_api_key=os.getenv("OPENAI_API_KEY")
                )
                
                # Display AI response
                st.markdown(response)
                
                # Add AI response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Data preview
    st.header("Data Preview")
    st.dataframe(filtered_df.head(), use_container_width=True)

def main():
    """Main entry point for the Streamlit app."""
    initialize_session_state()
    
    if not st.session_state.authenticated:
        login()
    else:
        main_app()

if __name__ == "__main__":
    main()
