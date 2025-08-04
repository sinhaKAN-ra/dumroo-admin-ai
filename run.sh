#!/bin/bash

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    
    echo "Installing dependencies..."
    python3 -m pip install --upgrade pip
    python3 -m pip install -r requirements.txt --no-cache-dir
    
    # Ensure langchain-community is installed with a specific version
    python3 -m pip install langchain-community==0.0.10 --force-reinstall
fi

# Verify Streamlit is installed
if ! command -v streamlit &> /dev/null; then
    echo "Streamlit not found. Installing..."
    python3 -m pip install streamlit
fi

# Set Python path
export PYTHONPATH=$PYTHONPATH:$(pwd)

# Run the Streamlit app
echo "Starting Dumroo Admin AI..."
streamlit run src/dumroo_admin_ai/app_ui.py
