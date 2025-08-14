"""
06_multiple_browsers.py
Intermediate example: Testing across multiple browsers.
"""

from playwright.sync_api import sync_playwright

def multiple_browsers_demo():
    """Demonstrates testing across multiple browsers with Playwright."""
    with sync_playwright() as p:
        browsers = [
            ("Chromium", p.chromium),
            ("Firefox", p.firefox),
            ("WebKit", p.webkit)
        ]
        
        for browser_name, browser_type in browsers:
            print(f"\nTesting with {browser_name}:")
            
            try:
                browser = browser_type.launch(headless=True)
                page = browser.new_page()
                
                # Navigate to Google
                page.goto("https://www.google.com")
                
                # Get browser info
                title = page.title()
                user_agent = page.evaluate("navigator.userAgent")
                
                print(f"  Title: {title}")
                print(f"  User Agent: {user_agent[:50]}...")
                
                # Perform search
                page.fill("input[name='q']", f"{browser_name} automation")
                page.press("input[name='q']", "Enter")
                
                # Wait for results
                page.wait_for_selector("#search", timeout=10000)
                results = page.locator("h3").all()
                
                print(f"  Found {len(results)} search results")
                
                browser.close()
                print(f"  ✓ {browser_name} test completed successfully")
                
            except Exception as e:
                print(f"  ✗ {browser_name} test failed: {e}")

if __name__ == "__main__":
    multiple_browsers_demo() 