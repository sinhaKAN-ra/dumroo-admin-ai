#!/usr/bin/env python3
"""
Launcher script for Dumroo Admin AI Streamlit app.
This script ensures proper Python path resolution when running the app.
"""
import os
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = str(Path(__file__).parent.absolute())
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Import and run the Streamlit app
from src.dumroo_admin_ai import app_ui

if __name__ == "__main__":
    # This will be handled by Streamlit's magic
    pass
