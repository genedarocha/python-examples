"""
01_basic_x_navigation.py
Basic example: Navigate to X.com and validate homepage elements.
"""

from playwright.sync_api import sync_playwright
import os
from dotenv import load_dotenv

load_dotenv()

def basic_x_navigation():
    """Navigate to X.com and validate basic homepage elements."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to X.com
            page.goto("https://x.com")
            
            # Wait for page to load
            page.wait_for_load_state("networkidle")
            
            # Validate page title
            title = page.title()
            print(f"Page title: {title}")
            
            # Check for key elements on homepage
            elements_to_check = [
                "Sign up",
                "Sign in", 
                "Create account",
                "What's happening"
            ]
            
            found_elements = []
            for element_text in elements_to_check:
                try:
                    element = page.get_by_text(element_text, timeout=5000)
                    if element.is_visible():
                        found_elements.append(element_text)
                except:
                    pass
            
            print(f"Found homepage elements: {found_elements}")
            
            # Take screenshot
            page.screenshot(path="screenshots/x_homepage.png")
            print("Screenshot saved: x_homepage.png")
            
            # Validate URL
            current_url = page.url
            assert "x.com" in current_url, f"Expected x.com in URL, got {current_url}"
            
            print("✓ Basic X.com navigation test passed")
            
        except Exception as e:
            print(f"✗ Test failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    # Create screenshots directory
    os.makedirs("screenshots", exist_ok=True)
    basic_x_navigation() 