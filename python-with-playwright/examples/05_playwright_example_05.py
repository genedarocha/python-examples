"""
05_playwright_example_05.py
Playwright Example 05: Advanced browser automation.
"""

from playwright.sync_api import sync_playwright

def playwright_example_05():
    """Playwright example 05 demonstrating automation features."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            page.goto("https://www.google.com")
            page.wait_for_load_state("networkidle")
            
            print(f"✓ Playwright Example 05 completed")
            
        except Exception as e:
            print(f"✗ Example 05 failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    playwright_example_05()
