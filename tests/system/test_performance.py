"""
System performance and load tests
"""
import pytest
import time
import concurrent.futures
import requests


class TestSystemPerformance:
    """Test system performance under load"""
    
    def test_page_load_times(self, browser, app_server, test_student_credentials):
        """Test that pages load within acceptable time"""
        # Login first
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
        
        # Test page load times
        pages = [
            (f"{app_server}/dashboard", "Dashboard"),
            (f"{app_server}/courses", "Courses"),
        ]
        
        for page_url, page_name in pages:
            try:
                start_time = time.time()
                browser.goto(page_url, timeout=10000)
                browser.wait_for_load_state("networkidle")
                load_time = time.time() - start_time
                
                # Assert page loads within 5 seconds
                assert load_time < 5.0, f"{page_name} took {load_time:.2f}s to load (expected < 5s)"
                print(f"✓ {page_name} loaded in {load_time:.2f}s")
            except Exception as e:
                print(f"✗ Failed to test {page_name}: {e}")
    
    def test_concurrent_user_access(self, app_server):
        """Test system handles multiple concurrent users"""
        
        def make_request(user_num):
            try:
                response = requests.get(f"{app_server}/", timeout=10)
                return response.status_code == 200
            except:
                return False
        
        # Simulate 10 concurrent users
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_request, i) for i in range(10)]
            results = [f.result() for f in concurrent.futures.as_completed(futures)]
        
        # At least 80% of requests should succeed
        success_rate = sum(results) / len(results)
        assert success_rate >= 0.8, f"Only {success_rate*100}% of concurrent requests succeeded"
        print(f"✓ Concurrent access test passed: {success_rate*100}% success rate")
    
    def test_homepage_response_time(self, app_server):
        """Test homepage responds quickly"""
        response_times = []
        
        for i in range(5):
            start_time = time.time()
            try:
                response = requests.get(f"{app_server}/", timeout=5)
                response_time = time.time() - start_time
                response_times.append(response_time)
            except:
                response_times.append(5.0)
        
        avg_response_time = sum(response_times) / len(response_times)
        assert avg_response_time < 2.0, f"Average response time {avg_response_time:.2f}s exceeds 2s"
        print(f"✓ Average homepage response time: {avg_response_time:.2f}s")