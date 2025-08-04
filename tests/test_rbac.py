"""Tests for the RBAC module."""

import pytest
from dumroo_admin_ai.rbac import get_user_role, check_access


def test_get_user_role():
    """Test getting user roles."""
    # Test existing user
    assert get_user_role('alice') == {
        'role': 'teacher',
        'grade': 10,
        'class': 'A',
        'region': 'North'
    }
    
    # Test non-existent user
    assert get_user_role('nonexistent') is None


def test_check_access_teacher():
    """Test access control for teacher role."""
    teacher_role = get_user_role('alice')  # Grade 10, Class A, North
    
    # Should have access to their own class
    assert check_access(teacher_role, "Show me students in Class A") is True
    
    # Should have access to their grade
    assert check_access(teacher_role, "What's the average for Grade 10?") is True
    
    # Should have access to their region
    assert check_access(teacher_role, "List students from North region") is True
    
    # Should not have access to other classes
    assert check_access(teacher_role, "Show me students in Class B") is False
    
    # Should not have access to other grades
    assert check_access(teacher_role, "What's the average for Grade 11?") is False


def test_check_access_student():
    """Test access control for student role."""
    student_role = get_user_role('eve')  # Student ID 5
    
    # Should have access to their own data
    assert check_access(student_role, "What's my score?") is True
    assert check_access(student_role, "Show my information") is True
    
    # Should not have access to other students' data
    assert check_access(student_role, "Show all students") is False
    assert check_access(student_role, "What's Alice's score?") is False


def test_check_access_admin():
    """Test access control for admin role."""
    admin_role = get_user_role('charlie')  # Admin for East region
    
    # Should have access to their region
    assert check_access(admin_role, "Show students from East") is True
    
    # Should not have access to other regions
    assert check_access(admin_role, "Show students from West") is False


def test_check_access_super_admin():
    """Test access control for super admin role."""
    super_admin_role = get_user_role('david')  # Super admin
    
    # Should have access to everything
    assert check_access(super_admin_role, "Show all students") is True
    assert check_access(super_admin_role, "What's the average score?") is True
