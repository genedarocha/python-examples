"""
02_element_interactions.py
Basic example: Finding elements and performing interactions.
"""

from playwright.sync_api import sync_playwright
import time

def element_interactions():
    """Demonstrates basic element interactions with Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            page.goto("https://www.google.com")
            
            # Find search box and type
            search_box = page.locator("input[name='q']")
            search_box.fill("Playwright Python")
            
            # Press Enter to search
            search_box.press("Enter")
            
            # Wait for results to load
            page.wait_for_selector("#search")
            
            # Get search results
            results = page.locator("h3").all()
            print(f"Found {len(results)} search results")
            
            # Print first few results
            for i, result in enumerate(results[:3], 1):
                print(f"{i}. {result.text_content()}")
                
        finally:
            browser.close()

if __name__ == "__main__":
    element_interactions() 