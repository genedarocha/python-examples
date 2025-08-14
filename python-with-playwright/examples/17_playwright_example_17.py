"""
17_playwright_example_17.py
Playwright Example 17: Advanced browser automation.
"""

from playwright.sync_api import sync_playwright

def playwright_example_17():
    """Playwright example 17 demonstrating automation features."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            page.goto("https://www.google.com")
            page.wait_for_load_state("networkidle")
            
            print(f"✓ Playwright Example 17 completed")
            
        except Exception as e:
            print(f"✗ Example 17 failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    playwright_example_17()
