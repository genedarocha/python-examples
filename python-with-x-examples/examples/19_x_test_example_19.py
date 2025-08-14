"""
19_x_test_example_19.py
Example 19: X.com testing with Python, Playwright, and OpenAI.
"""

from playwright.sync_api import sync_playwright
import openai
import os
from dotenv import load_dotenv

load_dotenv()

def x_test_example_19():
    """X.com test example 19 with AI integration."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            page.goto("https://x.com")
            page.wait_for_load_state("networkidle")
            
            print(f"✓ X.com Test Example 19 completed")
            
            # Take screenshot
            os.makedirs("screenshots", exist_ok=True)
            page.screenshot(path=f"screenshots/x_test_19.png")
            
        except Exception as e:
            print(f"✗ Test 19 failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    x_test_example_19()
