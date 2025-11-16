"""
Security tests for authentication and authorization
"""
import pytest
from werkzeug.security import generate_password_hash


class TestSecurityAuthentication:
    """Test authentication security measures"""
    
    def test_sql_injection_prevention(self, test_client):
        """Test that SQL injection attempts are prevented"""
        malicious_inputs = [
            "' OR '1'='1",
            "admin'--",
            "' OR 1=1--",
            "<script>alert('xss')</script>"
        ]
        
        for malicious in malicious_inputs:
            response = test_client.post('/login', data={
                'username': malicious,
                'password': malicious
            })
            # Should not crash or return sensitive data
            assert response.status_code in [200, 401, 403]
            assert 'error' in response.data.decode().lower() or 'invalid' in response.data.decode().lower()
    
    def test_unauthorized_access_blocked(self, test_client, test_db):
        """Test that unauthorized users cannot access protected resources"""
        # Create a student
        student_id = test_db['users'].insert_one({
            'username': 'security_student',
            'password': generate_password_hash('password'),
            'role': 'student'
        }).inserted_id
        
        # Login as student
        test_client.post('/login', data={
            'username': 'security_student',
            'password': 'password'
        })
        
        # Try to access teacher-only routes
        teacher_routes = [
            '/course/create',
            '/admin/courses'
        ]
        
        for route in teacher_routes:
            response = test_client.get(route)
            assert response.status_code in [403, 302]  # Forbidden or redirect
            print(f"✓ {route} properly protected")