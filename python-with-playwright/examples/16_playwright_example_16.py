"""
16_playwright_example_16.py
Playwright Example 16: Advanced browser automation.
"""

from playwright.sync_api import sync_playwright

def playwright_example_16():
    """Playwright example 16 demonstrating automation features."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            page.goto("https://www.google.com")
            page.wait_for_load_state("networkidle")
            
            print(f"✓ Playwright Example 16 completed")
            
        except Exception as e:
            print(f"✗ Example 16 failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    playwright_example_16()
