"""Main application module for DumrooAdminAI.

This module provides the main application interface for the DumrooAdminAI system.
"""

import os
import sys
import argparse
import pandas as pd
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Add the parent directory to the path so we can import our package
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dumroo_admin_ai.data_handler import load_student_data
from dumroo_admin_ai.rbac import get_user_role
from dumroo_admin_ai.query_processor import answer_query_with_rbac


def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description='DumrooAdminAI - Student Data Query System')
    parser.add_argument('--data', type=str, default='data/student_data.csv',
                      help='Path to the student data CSV file')
    parser.add_argument('--username', type=str, required=True,
                      help='Username for authentication')
    parser.add_argument('--query', type=str, required=False,
                      help='Query to process (if not provided, will enter interactive mode)')
    return parser.parse_args()


def get_user_input(prompt: str) -> str:
    """Get input from the user with proper handling for both Python 2 and 3."""
    try:
        return input(prompt)
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)
    except Exception:
        return input(prompt)


def main():
    """Main entry point for the DumrooAdminAI application."""
    # Load environment variables
    load_dotenv()
    
    # Parse command line arguments
    args = parse_arguments()
    
    # Load student data
    try:
        df = load_student_data(args.data)
    except Exception as e:
        print(f"Error loading student data: {e}")
        sys.exit(1)
    
    # Get user role
    user_role = get_user_role(args.username)
    if not user_role:
        print(f"Error: User '{args.username}' not found or invalid role.")
        sys.exit(1)
    
    # If query is provided as argument, process it and exit
    if args.query:
        response = answer_query_with_rbac(
            df=df,
            user_role=user_role,
            query=args.query,
            openai_api_key=os.getenv('OPENAI_API_KEY')
        )
        print(f"\nQuery: {args.query}")
        print(f"Response: {response}")
        return
    
    # Interactive mode
    print(f"\nWelcome to DumrooAdminAI, {args.username}!")
    print("Your role:", user_role)
    print("Type 'exit' or press Ctrl+C to quit.\n")
    
    while True:
        try:
            # Get user query
            query = get_user_input("Enter your query: ")
            
            # Check for exit command
            if query.lower() in ('exit', 'quit'):
                print("Goodbye!")
                break
            
            # Process the query
            response = answer_query_with_rbac(
                df=df,
                user_role=user_role,
                query=query,
                openai_api_key=os.getenv('OPENAI_API_KEY')
            )
            
            # Display the response
            print(f"\nResponse: {response}\n")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    main()
