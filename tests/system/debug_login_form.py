"""
Debug script to inspect login form
"""
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
sys.path.insert(0, project_root)

from playwright.sync_api import sync_playwright
import time
import subprocess
import signal

# Start Flask server
print("Starting Flask server...")
proc = subprocess.Popen(
    ['python', 'app.py'],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    preexec_fn=os.setsid
)

time.sleep(5)

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)  # Must be True in dev container
        page = browser.new_page()
        
        print("\nNavigating to login page...")
        page.goto("http://localhost:5000/login")
        page.wait_for_load_state("networkidle")
        
        # Save HTML
        os.makedirs("tests/system/screenshots", exist_ok=True)
        with open("tests/system/screenshots/debug_login.html", "w") as f:
            f.write(page.content())
        
        print("\n=== PAGE INFO ===")
        print(f"URL: {page.url}")
        print(f"Title: {page.title()}")
        
        # Get all inputs
        print("\n=== ALL INPUT FIELDS ===")
        inputs = page.locator("input").all()
        print(f"Total inputs found: {len(inputs)}")
        
        for i, inp in enumerate(inputs):
            try:
                name = inp.get_attribute("name") or "N/A"
                input_type = inp.get_attribute("type") or "text"
                input_id = inp.get_attribute("id") or "N/A"
                placeholder = inp.get_attribute("placeholder") or "N/A"
                input_class = inp.get_attribute("class") or "N/A"
                is_visible = inp.is_visible()
                
                print(f"\nInput {i+1}:")
                print(f"  name: {name}")
                print(f"  type: {input_type}")
                print(f"  id: {input_id}")
                print(f"  class: {input_class}")
                print(f"  placeholder: {placeholder}")
                print(f"  visible: {is_visible}")
            except Exception as e:
                print(f"  Error: {e}")
        
        # Get all buttons
        print("\n=== ALL BUTTONS ===")
        buttons = page.locator("button").all()
        print(f"Total buttons found: {len(buttons)}")
        
        for i, btn in enumerate(buttons):
            try:
                button_type = btn.get_attribute("type") or "N/A"
                button_text = btn.text_content() or "N/A"
                button_class = btn.get_attribute("class") or "N/A"
                is_visible = btn.is_visible()
                
                print(f"\nButton {i+1}:")
                print(f"  type: {button_type}")
                print(f"  text: {button_text.strip()}")
                print(f"  class: {button_class}")
                print(f"  visible: {is_visible}")
            except Exception as e:
                print(f"  Error: {e}")
        
        # Get form action
        print("\n=== FORM INFO ===")
        forms = page.locator("form").all()
        print(f"Total forms found: {len(forms)}")
        
        for i, form in enumerate(forms):
            try:
                action = form.get_attribute("action") or "N/A"
                method = form.get_attribute("method") or "N/A"
                form_class = form.get_attribute("class") or "N/A"
                print(f"\nForm {i+1}:")
                print(f"  action: {action}")
                print(f"  method: {method}")
                print(f"  class: {form_class}")
            except Exception as e:
                print(f"  Error: {e}")
        
        print("\n=== FILES SAVED ===")
        print("HTML: tests/system/screenshots/debug_login.html")
        
        # Take screenshot
        page.screenshot(path="tests/system/screenshots/debug_login.png")
        print("Screenshot: tests/system/screenshots/debug_login.png")
        
        # Also extract just the form HTML
        try:
            form_html = page.locator("form").first.inner_html()
            with open("tests/system/screenshots/debug_login_form.html", "w") as f:
                f.write(form_html)
            print("Form HTML: tests/system/screenshots/debug_login_form.html\n")
        except:
            print("Could not extract form HTML\n")
        
        browser.close()

finally:
    # Stop Flask server
    print("\nStopping Flask server...")
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
        proc.wait(timeout=5)
    except:
        proc.kill()
    print("Done!")