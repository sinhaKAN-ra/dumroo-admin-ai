"""Data handling module for DumrooAdminAI.

This module provides functionality to load, filter, and manage student data.
"""

import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
import os


def generate_sample_data(output_path: str = 'data/student_data.csv') -> pd.DataFrame:
    """Generate sample student data and save it to a CSV file.
    
    Args:
        output_path: Path where to save the generated CSV file.
        
    Returns:
        DataFrame containing the generated student data.
    """
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Create sample data
    data = {
        'StudentID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
        'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Heidi', 'Ivan', 'Judy', 'Mallory', 'Trent', 'Walter', 'Wendy', 'Peggy'],
        'Grade': [10, 11, 10, 12, 11, 10, 12, 11, 10, 12, 10, 11, 12, 11, 10],
        'Class': ['A', 'B', 'A', 'C', 'B', 'C', 'A', 'C', 'B', 'A', 'A', 'B', 'C', 'C', 'B'],
        'Region': ['North', 'South', 'East', 'West', 'North', 'South', 'East', 'West', 'North', 'South', 'East', 'West', 'North', 'South', 'East'],
        'Score': [85, 92, 78, 95, 88, 76, 90, 81, 89, 93, 77, 84, 91, 86, 80],
        'Submission Status': ['Submitted'] * 15,
        'Date': [datetime.now() - timedelta(days=i) for i in range(15)]
    }
    
    # Set some submissions as Missing
    data['Submission Status'][2] = 'Missing'  # Charlie
    data['Submission Status'][5] = 'Missing'  # Frank
    data['Submission Status'][10] = 'Missing'  # Mallory
    
    # Create DataFrame and save to CSV
    df = pd.DataFrame(data)
    df.to_csv(output_path, index=False)
    return df


def load_student_data(file_path: str = 'data/student_data.csv') -> pd.DataFrame:
    """Load student data from a CSV file.
    
    Args:
        file_path: Path to the CSV file containing student data.
        
    Returns:
        DataFrame containing the student data.
        
    Raises:
        FileNotFoundError: If the specified file does not exist.
    """
    if not os.path.exists(file_path):
        # If file doesn't exist, generate sample data
        return generate_sample_data(file_path)
    return pd.read_csv(file_path, parse_dates=['Date'])


def filter_data_by_role(df: pd.DataFrame, user_role: Dict[str, Any]) -> pd.DataFrame:
    """Filter the DataFrame based on the user's role and permissions.
    
    Args:
        df: The input pandas DataFrame.
        user_role: A dictionary representing the user's role and permissions.
        
    Returns:
        A filtered pandas DataFrame based on the user's permissions.
    """
    if not user_role:
        return pd.DataFrame()  # Return empty DataFrame for invalid roles
        
    role = user_role.get('role', '').lower()
    
    if role == 'super_admin':
        return df
    elif role == 'admin':
        if 'region' in user_role:
            return df[df['Region'] == user_role['region']]
        return df
    elif role == 'teacher':
        filtered_df = df.copy()
        if 'grade' in user_role:
            filtered_df = filtered_df[filtered_df['Grade'] == user_role['grade']]
        if 'class' in user_role:
            filtered_df = filtered_df[filtered_df['Class'] == user_role['class']]
        if 'region' in user_role:
            filtered_df = filtered_df[filtered_df['Region'] == user_role['region']]
        return filtered_df
    elif role == 'student':
        if 'student_id' in user_role:
            return df[df['StudentID'] == user_role['student_id']]
        return pd.DataFrame()  # No access if student ID not specified
    else:
        return pd.DataFrame()  # No access for unknown roles
