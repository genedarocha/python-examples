"""
02_login_flow_test.py
Basic example: Test X.com login flow and form validation.
"""

from playwright.sync_api import sync_playwright
import os
from dotenv import load_dotenv

load_dotenv()

def test_login_flow():
    """Test X.com login flow and form validation."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to X.com
            page.goto("https://x.com")
            page.wait_for_load_state("networkidle")
            
            # Click on Sign in button
            try:
                sign_in_button = page.get_by_text("Sign in").first
                sign_in_button.click()
                print("Clicked Sign in button")
            except:
                print("Sign in button not found, trying alternative selectors")
                page.click("a[href='/login']")
            
            # Wait for login page to load
            page.wait_for_url("**/login**", timeout=10000)
            print("Login page loaded")
            
            # Test empty form submission
            try:
                next_button = page.get_by_text("Next").first
                next_button.click()
                
                # Check for validation messages
                page.wait_for_timeout(2000)
                error_messages = page.locator("[data-testid='error-message']").all()
                if error_messages:
                    print("✓ Form validation working - empty form shows errors")
                else:
                    print("! No validation errors found for empty form")
                    
            except Exception as e:
                print(f"Error testing empty form: {e}")
            
            # Test with invalid email format
            try:
                email_input = page.locator("input[name='text']").first
                email_input.fill("invalid-email")
                
                next_button = page.get_by_text("Next").first
                next_button.click()
                
                page.wait_for_timeout(2000)
                print("✓ Tested invalid email format")
                
            except Exception as e:
                print(f"Error testing invalid email: {e}")
            
            # Test with valid email format (but non-existent account)
            try:
                email_input = page.locator("input[name='text']").first
                email_input.clear()
                email_input.fill("test@example.com")
                
                next_button = page.get_by_text("Next").first
                next_button.click()
                
                page.wait_for_timeout(3000)
                print("✓ Tested valid email format")
                
            except Exception as e:
                print(f"Error testing valid email: {e}")
            
            # Take screenshot of login page
            page.screenshot(path="screenshots/x_login_page.png")
            print("Screenshot saved: x_login_page.png")
            
            print("✓ Login flow test completed")
            
        except Exception as e:
            print(f"✗ Login flow test failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    os.makedirs("screenshots", exist_ok=True)
    test_login_flow() 