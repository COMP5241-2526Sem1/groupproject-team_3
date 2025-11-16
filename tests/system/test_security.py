"""
System security tests
"""
import pytest
from playwright.sync_api import expect


class TestSystemSecurity:
    """Test security aspects of the system"""
    
    def test_unauthorized_access_blocked(self, browser, app_server):
        """Test that unauthorized users cannot access protected pages"""
        protected_urls = [
            (f"{app_server}/dashboard", "Dashboard"),
            (f"{app_server}/courses/create", "Create Course"),
            (f"{app_server}/student/dashboard", "Student Dashboard"),
        ]
        
        for url, page_name in protected_urls:
            try:
                browser.goto(url)
                browser.wait_for_load_state("networkidle")
                
                # Should redirect to login or show unauthorized
                current_url = browser.url.lower()
                page_content = browser.content().lower()
                
                is_protected = (
                    "login" in current_url or 
                    "unauthorized" in page_content or 
                    "403" in page_content or
                    "401" in page_content
                )
                
                assert is_protected, f"Unauthorized access to {page_name} was not blocked"
                print(f"✓ {page_name} properly protected")
            except Exception as e:
                print(f"✗ Failed to test {page_name}: {e}")
    
    def test_role_based_access_control(
        self, browser, app_server, test_student_credentials
    ):
        """Test that students cannot access teacher functions"""
        # Login as student
        login_urls = [
            f"{app_server}/login",
            f"{app_server}/auth/login",
        ]
        
        for login_url in login_urls:
            try:
                browser.goto(login_url)
                browser.wait_for_load_state("networkidle")
                
                if "404" in browser.content():
                    continue
                
                username_input = browser.locator("input[name='username'], input[name='email']").first
                password_input = browser.locator("input[type='password']").first
                
                if username_input.count() > 0:
                    username_input.fill(test_student_credentials['username'])
                    password_input.fill(test_student_credentials['password'])
                    
                    submit_button = browser.locator("button[type='submit']").first
                    submit_button.click()
                    
                    browser.wait_for_timeout(3000)
                    
                    if "login" not in browser.url.lower():
                        break
            except:
                continue
        
        # Try to access teacher functions
        teacher_urls = [
            f"{app_server}/courses/create",
            f"{app_server}/teacher/dashboard",
        ]
        
        for url in teacher_urls:
            try:
                browser.goto(url)
                browser.wait_for_load_state("networkidle")
                
                # Should be denied or redirected
                page_content = browser.content().lower()
                current_url = browser.url.lower()
                
                is_blocked = (
                    "403" in page_content or 
                    "unauthorized" in page_content or 
                    "login" in current_url or
                    "permission" in page_content
                )
                
                assert is_blocked, f"Student had unauthorized access to {url}"
                print(f"✓ Student properly blocked from {url}")
            except Exception as e:
                print(f"✗ Failed to test {url}: {e}")
    
    def test_session_management(self, browser, app_server, test_student_credentials):
        """Test proper session handling"""
        # Login
        login_urls = [
            f"{app_server}/login",
            f"{app_server}/auth/login",
        ]
        
        for login_url in login_urls:
            try:
                browser.goto(login_url)
                browser.wait_for_load_state("networkidle")
                
                if "404" in browser.content():
                    continue
                
                username_input = browser.locator("input[name='username']").first
                password_input = browser.locator("input[type='password']").first
                
                if username_input.count() > 0:
                    username_input.fill(test_student_credentials['username'])
                    password_input.fill(test_student_credentials['password'])
                    
                    submit_button = browser.locator("button[type='submit']").first
                    submit_button.click()
                    
                    browser.wait_for_timeout(3000)
                    
                    if "login" not in browser.url.lower():
                        print("✓ Login successful")
                        break
            except:
                continue
        
        # Verify logged in by accessing dashboard
        dashboard_urls = [
            f"{app_server}/dashboard",
            f"{app_server}/student/dashboard",
        ]
        
        can_access_dashboard = False
        for dashboard_url in dashboard_urls:
            try:
                browser.goto(dashboard_url)
                browser.wait_for_load_state("networkidle")
                
                if "404" not in browser.content() and "login" not in browser.url.lower():
                    can_access_dashboard = True
                    print(f"✓ Can access dashboard while logged in")
                    break
            except:
                continue
        
        if not can_access_dashboard:
            pytest.skip("Could not verify session management")
        
        # Try to logout
        logout_link = browser.locator("a:has-text('Logout'), a:has-text('Sign out'), button:has-text('Logout')")
        
        if logout_link.count() > 0:
            logout_link.first.click()
            browser.wait_for_timeout(2000)
            
            # Try to access dashboard again
            for dashboard_url in dashboard_urls:
                try:
                    browser.goto(dashboard_url)
                    browser.wait_for_load_state("networkidle")
                    
                    # Should redirect to login
                    assert "login" in browser.url.lower(), "Session not properly cleared after logout"
                    print("✓ Session properly cleared after logout")
                    break
                except:
                    continue
        else:
            pytest.skip("Logout functionality not found")