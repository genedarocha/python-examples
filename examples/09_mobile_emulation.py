"""
09_mobile_emulation.py
Intermediate example: Mobile device emulation with Playwright.
"""

from playwright.sync_api import sync_playwright

def mobile_emulation_demo():
    """Demonstrates mobile device emulation with Playwright."""
    with sync_playwright() as p:
        # Mobile devices to test
        devices = [
            "iPhone 12",
            "iPhone SE",
            "Pixel 5",
            "iPad",
            "Galaxy S9+"
        ]
        
        for device_name in devices:
            print(f"\nTesting on {device_name}:")
            
            try:
                # Get device configuration
                device = p.devices[device_name]
                browser = p.chromium.launch(headless=True)
                
                # Create page with device emulation
                page = browser.new_page(**device)
                
                # Navigate to Google
                page.goto("https://www.google.com")
                
                # Get viewport info
                viewport = page.viewport_size
                user_agent = page.evaluate("navigator.userAgent")
                
                print(f"  Viewport: {viewport['width']}x{viewport['height']}")
                print(f"  User Agent: {user_agent[:50]}...")
                
                # Test touch interactions
                search_box = page.locator("input[name='q']")
                search_box.tap()  # Use tap instead of click for mobile
                search_box.fill("Mobile testing")
                
                # Check if mobile keyboard appears (simulate)
                page.keyboard.press("Enter")
                
                # Wait for results
                page.wait_for_selector("#search", timeout=10000)
                
                # Take screenshot
                page.screenshot(path=f"screenshots/mobile_{device_name.replace(' ', '_').lower()}.png")
                print(f"  Screenshot saved for {device_name}")
                
                # Check responsive elements
                results = page.locator("h3").count()
                print(f"  Found {results} search results")
                
                browser.close()
                print(f"  ✓ {device_name} test completed")
                
            except Exception as e:
                print(f"  ✗ {device_name} test failed: {e}")

if __name__ == "__main__":
    mobile_emulation_demo() 