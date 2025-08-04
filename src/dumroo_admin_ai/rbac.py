"""Role-Based Access Control (RBAC) module for DumrooAdminAI.

This module provides functionality to manage user roles and check access permissions.
"""

from typing import Dict, Any, Optional

# User role database (in a real application, this would be in a database)
USER_ROLES = {
    'alice': {'role': 'teacher', 'grade': 10, 'class': 'A', 'region': 'North'},
    'bob': {'role': 'teacher', 'region': 'South'},
    'charlie': {'role': 'admin', 'region': 'East'},
    'david': {'role': 'super_admin'},  # Super admin has access to all data
    'eve': {'role': 'student', 'student_id': 5, 'grade': 11, 'class': 'B'},
    'frank': {'role': 'teacher', 'grade': 12, 'class': 'C'},
    'grace': {'role': 'teacher', 'grade': 10, 'class': 'A', 'region': 'West'},
    'heidi': {'role': 'teacher', 'grade': 11, 'class': 'B', 'region': 'North'},
    'ivan': {'role': 'teacher', 'grade': 10, 'class': 'B', 'region': 'South'},
    'judy': {'role': 'admin', 'region': 'West'},
    'mallory': {'role': 'student', 'student_id': 11, 'grade': 10, 'class': 'A'},
    'trent': {'role': 'teacher', 'grade': 11, 'class': 'B', 'region': 'East'},
    'walter': {'role': 'teacher', 'grade': 12, 'class': 'C', 'region': 'North'},
    'wendy': {'role': 'teacher', 'grade': 11, 'class': 'C', 'region': 'South'},
    'peggy': {'role': 'student', 'student_id': 15, 'grade': 10, 'class': 'B'}
}


def get_user_role(username: str) -> Optional[Dict[str, Any]]:
    """Retrieve the user's role and permissions.
    
    Args:
        username: The username to look up.
        
    Returns:
        A dictionary containing the user's role and permissions, or None if not found.
    """
    return USER_ROLES.get(username.lower())


def check_access(user_role: Dict[str, Any], query: str) -> bool:
    """Check if the user's role has permission to access data related to the query.
    
    Args:
        user_role: A dictionary representing the user's role and permissions.
        query: The natural language query string.
        
    Returns:
        True if the user has access, False otherwise.
    """
    if not user_role:
        return False
        
    role = user_role.get('role', '').lower()
    query_lower = query.lower()
    
    # Super admins have access to everything
    if role == 'super_admin':
        return True
        
    # Admins have access to data within their region
    if role == 'admin':
        if 'region' not in user_role:
            return False
            
        # Check if query is asking for data outside their region
        regions = ['north', 'south', 'east', 'west']
        for region in regions:
            if region in query_lower and region != user_role['region'].lower():
                return False
        return True
    
    # Teachers have access to data for their grade/class/region
    elif role == 'teacher':
        # Check if query is asking for data outside their grade
        if 'grade' in user_role and f'grade {user_role["grade"]}' not in query_lower:
            for grade in range(9, 13):
                if str(grade) in query_lower and grade != user_role['grade']:
                    return False
        
        # Check if query is asking for data outside their class
        if 'class' in user_role and f'class {user_role["class"].lower()}' not in query_lower:
            for class_letter in ['a', 'b', 'c']:
                if f'class {class_letter}' in query_lower and class_letter != user_role['class'].lower():
                    return False
        
        # Check if query is asking for data outside their region
        if 'region' in user_role and user_role['region'].lower() not in query_lower:
            regions = ['north', 'south', 'east', 'west']
            for region in regions:
                if region in query_lower and region != user_role['region'].lower():
                    return False
        
        return True
    
    # Students can only access their own data
    elif role == 'student':
        if 'student_id' not in user_role:
            return False
        
        # Check if query is asking for data other than their own
        if 'all' in query_lower or 'every' in query_lower or 'list' in query_lower:
            return False
            
        # Check if query is asking for their specific data
        student_terms = [
            'my', 'me', 'i ', 'mine', 'myself',
            f"student {user_role['student_id']}",
            f"id {user_role['student_id']}",
            f"studentid {user_role['student_id']}"
        ]
        
        return any(term in query_lower for term in student_terms)
    
    return False
