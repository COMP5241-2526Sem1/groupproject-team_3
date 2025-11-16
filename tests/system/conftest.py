import pytest
from playwright.sync_api import sync_playwright
import subprocess
import time
import os
import signal

@pytest.fixture(scope="session", autouse=True)
def setup_test_data():
    """Ensure test data exists before running system tests"""
    print("\n" + "="*60)
    print("Setting up system test prerequisites...")
    print("="*60)
    
    try:
        from services.db_service import DatabaseService
        from werkzeug.security import generate_password_hash
        from bson import ObjectId
        
        db_service = DatabaseService()
        db_service._ensure_connection()
        db = db_service.db
        
        if db is None:
            pytest.skip("Database connection failed")
            return
        
        # Ensure student account exists
        student = db['users'].find_one({'username': 'student_demo'})
        if not student:
            student_id = ObjectId()
            db['users'].insert_one({
                '_id': student_id,
                'username': 'student_demo',
                'password': generate_password_hash('student123'),
                'email': 'student@test.com',
                'role': 'student',
                'student_id': '20231234'
            })
            print("✓ Created student_demo account")
        else:
            print(f"✓ Student account exists: {student['username']}")
        
        # Ensure teacher account exists
        teacher = db['users'].find_one({'username': 'teacher_demo'})
        if not teacher:
            teacher_id = ObjectId()
            db['users'].insert_one({
                '_id': teacher_id,
                'username': 'teacher_demo',
                'password': generate_password_hash('teacher123'),
                'email': 'teacher@test.com',
                'role': 'teacher'
            })
            teacher = db['users'].find_one({'_id': teacher_id})
            print("✓ Created teacher_demo account")
        else:
            print(f"✓ Teacher account exists: {teacher['username']}")
        
        # Ensure at least one course exists
        course_count = db['courses'].count_documents({})
        if course_count == 0:
            db['courses'].insert_one({
                '_id': ObjectId(),
                'name': 'System Test Course',
                'description': 'A course for system testing',
                'teacher_id': teacher['_id'],
                'students': [],
                'code': 'SYS101',
                'is_active': True
            })
            print("✓ Created test course")
        else:
            print(f"✓ Found {course_count} courses")
        
        print("="*60 + "\n")
    except Exception as e:
        print(f"⚠ Warning: Could not setup test data: {e}")
        import traceback
        traceback.print_exc()

@pytest.fixture(scope="session")
def app_server():
    """Start the Flask application server for system tests"""
    env = os.environ.copy()
    env['FLASK_ENV'] = 'testing'
    env['TESTING'] = 'true'
    
    print("\n" + "="*60)
    print("Starting Flask server for system tests...")
    print("="*60)
    
    proc = subprocess.Popen(
        ['python', 'app.py'],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        preexec_fn=os.setsid
    )
    
    time.sleep(5)
    
    import requests
    max_retries = 5
    for i in range(max_retries):
        try:
            response = requests.get("http://localhost:5000/", timeout=5)
            print(f"✓ Flask server started (status: {response.status_code})")
            print("="*60 + "\n")
            break
        except Exception as e:
            if i == max_retries - 1:
                try:
                    os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
                except:
                    pass
                pytest.fail(f"Flask server failed to start: {e}")
            print(f"  Waiting for server... (attempt {i+1}/{max_retries})")
            time.sleep(2)
    
    yield "http://localhost:5000"
    
    print("\n" + "="*60)
    print("Stopping Flask server...")
    print("="*60)
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
    except:
        pass
    
    try:
        proc.wait(timeout=5)
    except:
        proc.kill()
    print("✓ Flask server stopped\n")

@pytest.fixture(scope="session")
def browser_context():
    """Create Playwright browser context"""
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=['--no-sandbox', '--disable-setuid-sandbox']
        )
        # Create new context for each session
        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            ignore_https_errors=True
        )
        yield context
        context.close()
        browser.close()

@pytest.fixture
def browser(browser_context):
    """Create new page for each test and clear cookies"""
    page = browser_context.new_page()
    # Clear cookies before each test
    browser_context.clear_cookies()
    yield page
    page.close()

@pytest.fixture
def test_student_credentials():
    """Test student account credentials"""
    return {
        'username': 'student_demo',
        'password': 'student123',
        'student_id': '20231234'
    }

@pytest.fixture
def test_teacher_credentials():
    """Test teacher account credentials"""
    return {
        'username': 'teacher_demo',
        'password': 'teacher123'
    }

@pytest.fixture
def login_helper():
    """Helper function to perform login"""
    def do_login(browser, app_server, credentials, role='student'):
        """
        Attempt to login with given credentials
        
        Args:
            browser: Playwright page object
            app_server: Base URL of the server
            credentials: Dict with username and password
            role: 'student' or 'teacher' (for debugging/logging)
        
        Returns:
            bool: True if login successful, False otherwise
        """
        try:
            # Step 1: Clear cookies and logout first
            print(f"\n[LOGIN] Clearing session for {role}...")
            browser.context.clear_cookies()
            
            # Try to logout if already logged in
            try:
                browser.goto(f"{app_server}/logout", timeout=5000)
                browser.wait_for_timeout(1000)
            except:
                pass
            
            # Step 2: Navigate to login page
            login_url = f"{app_server}/login"
            print(f"[LOGIN] Navigating to {login_url}")
            browser.goto(login_url, timeout=10000)
            browser.wait_for_load_state("networkidle")
            
            os.makedirs("tests/system/screenshots", exist_ok=True)
            browser.screenshot(path=f"tests/system/screenshots/login_attempt_{role}.png")
            
            current_url = browser.url.lower()
            page_content = browser.content()
            
            # Check if we're on the login page or already logged in
            if "dashboard" in current_url or "welcome back" in page_content:
                print(f"[LOGIN] ⚠ Already logged in, trying to logout...")
                browser.goto(f"{app_server}/logout", timeout=5000)
                browser.wait_for_timeout(2000)
                browser.goto(login_url, timeout=10000)
                browser.wait_for_load_state("networkidle")
            
            # Check if login form is present
            if "404" in browser.content():
                print(f"[LOGIN] ✗ Login page not found")
                return False
            
            # Wait for form to be present
            try:
                browser.wait_for_selector("input[name='username']", timeout=5000)
            except:
                print(f"[LOGIN] ✗ Login form not found on page")
                # Save HTML for debugging
                with open(f"tests/system/screenshots/login_page_{role}.html", "w") as f:
                    f.write(browser.content())
                print(f"[LOGIN] Page HTML saved to tests/system/screenshots/login_page_{role}.html")
                return False
            
            # Step 3: Fill username
            print(f"[LOGIN] Filling username: {credentials['username']}")
            browser.fill("input[name='username']", credentials['username'])
            
            # Step 4: Fill password
            print(f"[LOGIN] Filling password")
            browser.fill("input[name='password']", credentials['password'])
            
            # Take screenshot before submit
            browser.screenshot(path=f"tests/system/screenshots/before_submit_{role}.png")
            
            # Step 5: Click submit button
            print(f"[LOGIN] Clicking submit button")
            browser.click("button[type='submit']")
            
            # Wait for navigation
            browser.wait_for_timeout(3000)
            browser.wait_for_load_state("networkidle")
            
            # Take screenshot after submit
            browser.screenshot(path=f"tests/system/screenshots/after_submit_{role}.png")
            
            current_url = browser.url.lower()
            page_content = browser.content().lower()
            
            print(f"[LOGIN] After submit URL: {browser.url}")
            
            # Check for success - should redirect away from login
            if "login" not in current_url and ("dashboard" in current_url or "dashboard" in page_content):
                print(f"[LOGIN] ✓ Login successful as {role}")
                return True
            elif "error" in page_content or "invalid" in page_content or "incorrect" in page_content:
                print(f"[LOGIN] ✗ Login failed - error message on page")
                return False
            else:
                print(f"[LOGIN] ⚠ Login status unclear at: {browser.url}")
                # If not on login page anymore, consider it success
                if "login" not in current_url:
                    print(f"[LOGIN] ✓ Redirected away from login, assuming success")
                    return True
                return False
                
        except Exception as e:
            print(f"[LOGIN] ✗ Exception during login: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    return do_login