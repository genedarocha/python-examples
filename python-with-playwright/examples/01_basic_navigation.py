"""
01_basic_navigation.py
Basic example: Page navigation with Playwright.
"""

from playwright.sync_api import sync_playwright

def basic_navigation():
    """Demonstrates basic page navigation with Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to Google
            page.goto("https://www.google.com")
            
            # Get page information
            title = page.title()
            url = page.url
            
            print(f"Page title: {title}")
            print(f"Current URL: {url}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    basic_navigation()
