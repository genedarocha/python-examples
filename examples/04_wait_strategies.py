"""
04_wait_strategies.py
Basic example: Different wait strategies in Playwright.
"""

from playwright.sync_api import sync_playwright

def wait_strategies():
    """Demonstrates various wait strategies with Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            page.goto("https://www.google.com")
            
            # Wait for element to be visible
            search_box = page.wait_for_selector("input[name='q']", state="visible")
            print("Search box is visible")
            
            # Wait for element to be attached to DOM
            page.wait_for_selector("input[name='q']", state="attached")
            print("Search box is attached to DOM")
            
            # Fill and submit
            search_box.fill("Playwright automation")
            search_box.press("Enter")
            
            # Wait for navigation
            page.wait_for_url("**/search?**")
            print("Navigation to search results completed")
            
            # Wait for search results
            page.wait_for_selector("#search", timeout=10000)
            print("Search results loaded")
            
            # Wait for specific text to appear
            page.wait_for_selector("text=Playwright", timeout=5000)
            print("Found 'Playwright' text on page")
            
            # Wait for function to return true
            page.wait_for_function("() => document.querySelectorAll('h3').length > 0")
            print("Search results are present")
            
        finally:
            browser.close()

if __name__ == "__main__":
    wait_strategies() 