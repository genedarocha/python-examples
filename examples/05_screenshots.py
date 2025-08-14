"""
05_screenshots.py
Basic example: Taking screenshots with Playwright.
"""

from playwright.sync_api import sync_playwright
import os

def screenshots_demo():
    """Demonstrates screenshot capabilities with Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)  # Headless for screenshots
        page = browser.new_page()
        
        try:
            # Create screenshots directory
            os.makedirs("screenshots", exist_ok=True)
            
            # Navigate to Google
            page.goto("https://www.google.com")
            
            # Take full page screenshot
            page.screenshot(path="screenshots/google_homepage.png")
            print("Full page screenshot saved: google_homepage.png")
            
            # Take screenshot of specific element
            search_box = page.locator("input[name='q']")
            search_box.screenshot(path="screenshots/search_box.png")
            print("Element screenshot saved: search_box.png")
            
            # Perform search
            search_box.fill("Playwright Python")
            search_box.press("Enter")
            page.wait_for_selector("#search")
            
            # Take screenshot of search results
            page.screenshot(path="screenshots/search_results.png", full_page=True)
            print("Search results screenshot saved: search_results.png")
            
            # Take screenshot with custom viewport
            page.set_viewport_size({"width": 1280, "height": 720})
            page.screenshot(path="screenshots/custom_viewport.png")
            print("Custom viewport screenshot saved: custom_viewport.png")
            
        finally:
            browser.close()

if __name__ == "__main__":
    screenshots_demo() 