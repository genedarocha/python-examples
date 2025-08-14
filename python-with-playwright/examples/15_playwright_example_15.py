"""
15_playwright_example_15.py
Playwright Example 15: Advanced browser automation.
"""

from playwright.sync_api import sync_playwright

def playwright_example_15():
    """Playwright example 15 demonstrating automation features."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            page.goto("https://www.google.com")
            page.wait_for_load_state("networkidle")
            
            print(f"✓ Playwright Example 15 completed")
            
        except Exception as e:
            print(f"✗ Example 15 failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    playwright_example_15()
