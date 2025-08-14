"""
02_element_interactions.py
Basic example: Element interactions with Playwright.
"""

from playwright.sync_api import sync_playwright

def element_interactions():
    """Demonstrates element interactions with Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            page.goto("https://www.google.com")
            
            # Find and interact with search box
            search_box = page.locator("input[name='q']")
            search_box.fill("Playwright Python")
            search_box.press("Enter")
            
            # Wait for results
            page.wait_for_selector("#search")
            
            # Count results
            results = page.locator("h3").count()
            print(f"Found {results} search results")
            
        finally:
            browser.close()

if __name__ == "__main__":
    element_interactions()
