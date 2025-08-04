"""Query processing module for DumrooAdminAI.

This module provides functionality to process natural language queries using LangChain.
"""

import os
from typing import Dict, Any, Optional
import pandas as pd
# Try importing from the main langchain package
from langchain.llms import OpenAI
# Fallback to openai if needed
try:
    from langchain.llms import OpenAI
except ImportError:
    from openai import OpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class QueryProcessor:
    """Processes natural language queries about student data."""
    
    def __init__(self, openai_api_key: Optional[str] = None):
        """Initialize the query processor with an optional OpenAI API key.
        
        Args:
            openai_api_key: Optional OpenAI API key. If not provided, will use OPENAI_API_KEY environment variable.
        """
        self.openai_api_key = openai_api_key or os.getenv('OPENAI_API_KEY')
        if not self.openai_api_key:
            raise ValueError(
                "OpenAI API key not provided. Either pass it to the constructor "
                "or set the OPENAI_API_KEY environment variable."
            )
        
        # Initialize the language model
        self.llm = OpenAI(
            temperature=0,
            openai_api_key=self.openai_api_key,
            model_name="gpt-3.5-turbo-instruct"
        )
        
        # Define the prompt template
        self.prompt_template = """You are a helpful assistant that answers questions about student data.
        
        Here is the data you have access to:
        {data_sample}
        
        Question: {question}
        
        Please provide a clear and concise answer based on the data. If you don't know the answer, say "I don't know".
        """
        
        # Create the LLM chain
        self.chain = LLMChain(
            llm=self.llm,
            prompt=PromptTemplate(
                input_variables=["data_sample", "question"],
                template=self.prompt_template
            )
        )
    
    def process_query(self, df: pd.DataFrame, query: str) -> str:
        """Process a natural language query about the student data.
        
        Args:
            df: The pandas DataFrame containing the student data.
            query: The natural language query.
            
        Returns:
            A string containing the answer to the query.
        """
        try:
            # Convert a sample of the data to a string for the prompt
            data_sample = df.head().to_string()
            
            # Get the response from the language model
            response = self.chain.run(data_sample=data_sample, question=query)
            
            return response.strip()
        except Exception as e:
            return f"Error processing query: {str(e)}"


def answer_query_with_rbac(
    df: pd.DataFrame,
    user_role: Dict[str, Any],
    query: str,
    openai_api_key: Optional[str] = None
) -> str:
    """Answer a natural language query about student data with role-based access control.
    
    Args:
        df: The input pandas DataFrame with student data.
        user_role: A dictionary representing the user's role and permissions.
        query: The natural language query string.
        openai_api_key: Optional OpenAI API key.
        
    Returns:
        A string containing the answer to the query, or an access denied message.
    """
    from .rbac import check_access
    from .data_handler import filter_data_by_role
    
    # Check if user has access to this query
    if not check_access(user_role, query):
        return "Access denied. You don't have permission to access this data."
    
    try:
        # Filter data based on user role
        filtered_df = filter_data_by_role(df, user_role)
        
        if filtered_df.empty:
            return "No data available based on your permissions."
        
        # Initialize the query processor
        processor = QueryProcessor(openai_api_key=openai_api_key)
        
        # Process the query
        return processor.process_query(filtered_df, query)
    except Exception as e:
        return f"Error: {str(e)}"
