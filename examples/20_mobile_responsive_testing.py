"""
20_mobile_responsive_testing.py
Advanced example: Testing mobile responsive design with Selenium.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

class MobileResponsiveTest:
    """Class for testing mobile responsive design."""
    
    # Common mobile device dimensions
    DEVICES = {
        'iPhone_12': {'width': 390, 'height': 844},
        'iPhone_SE': {'width': 375, 'height': 667},
        'iPad': {'width': 768, 'height': 1024},
        'Android_Phone': {'width': 360, 'height': 640},
        'Desktop': {'width': 1920, 'height': 1080}
    }
    
    def __init__(self):
        self.driver = None
    
    def setup_driver(self, device_name=None):
        """Setup Chrome driver with mobile emulation if specified."""
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        # Add mobile emulation if device specified
        if device_name and device_name in self.DEVICES:
            mobile_emulation = {
                "deviceMetrics": {
                    "width": self.DEVICES[device_name]['width'],
                    "height": self.DEVICES[device_name]['height'],
                    "pixelRatio": 2.0
                },
                "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15"
            }
            chrome_options.add_experimental_option("mobileEmulation", mobile_emulation)
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Set window size if not using mobile emulation
        if not device_name or device_name not in self.DEVICES:
            self.driver.set_window_size(1920, 1080)
    
    def test_responsive_layout(self, url="https://www.google.com"):
        """Test responsive layout across different screen sizes."""
        results = {}
        
        for device_name, dimensions in self.DEVICES.items():
            print(f"\nTesting on {device_name} ({dimensions['width']}x{dimensions['height']})")
            
            # Setup driver for this device
            if self.driver:
                self.driver.quit()
            
            self.setup_driver(device_name if device_name != 'Desktop' else None)
            
            try:
                # Navigate to the page
                self.driver.get(url)
                time.sleep(2)
                
                # Set window size for desktop testing
                if device_name == 'Desktop':
                    self.driver.set_window_size(dimensions['width'], dimensions['height'])
                
                # Capture basic metrics
                window_size = self.driver.get_window_size()
                page_title = self.driver.title
                
                # Check if search box is visible and accessible
                search_box = self.driver.find_element(By.NAME, "q")
                search_box_size = search_box.size
                search_box_location = search_box.location
                
                # Test interaction
                search_box.click()
                search_box.send_keys("mobile testing")
                
                # Take screenshot
                screenshot_name = f"screenshot_{device_name.lower()}.png"
                self.driver.save_screenshot(screenshot_name)
                
                # Store results
                results[device_name] = {
                    'window_size': window_size,
                    'page_title': page_title,
                    'search_box_size': search_box_size,
                    'search_box_location': search_box_location,
                    'screenshot': screenshot_name,
                    'status': 'PASS'
                }
                
                print(f"  ✓ Page loaded successfully")
                print(f"  ✓ Search box size: {search_box_size}")
                print(f"  ✓ Screenshot saved: {screenshot_name}")
                
            except Exception as e:
                results[device_name] = {
                    'error': str(e),
                    'status': 'FAIL'
                }
                print(f"  ✗ Error: {e}")
        
        return results
    
    def test_mobile_navigation(self):
        """Test mobile-specific navigation elements."""
        print("\nTesting mobile navigation...")
        
        # Setup mobile device
        self.setup_driver('iPhone_12')
        
        try:
            self.driver.get("https://www.google.com")
            time.sleep(2)
            
            # Check viewport meta tag (via JavaScript)
            viewport_meta = self.driver.execute_script("""
                var viewport = document.querySelector('meta[name="viewport"]');
                return viewport ? viewport.getAttribute('content') : null;
            """)
            
            print(f"Viewport meta tag: {viewport_meta}")
            
            # Check if page is mobile-optimized
            is_mobile_optimized = viewport_meta and 'width=device-width' in viewport_meta
            
            # Test touch interactions (simulate with click)
            search_box = self.driver.find_element(By.NAME, "q")
            
            # Check element size for touch-friendliness
            element_size = search_box.size
            is_touch_friendly = element_size['height'] >= 44  # iOS recommendation
            
            print(f"Search box height: {element_size['height']}px")
            print(f"Touch-friendly: {is_touch_friendly}")
            print(f"Mobile-optimized: {is_mobile_optimized}")
            
            return {
                'viewport_meta': viewport_meta,
                'mobile_optimized': is_mobile_optimized,
                'touch_friendly': is_touch_friendly,
                'element_size': element_size
            }
            
        except Exception as e:
            print(f"Error in mobile navigation test: {e}")
            return {'error': str(e)}
    
    def cleanup(self):
        """Clean up resources."""
        if self.driver:
            self.driver.quit()

def mobile_responsive_testing_demo():
    """Main function to demonstrate mobile responsive testing."""
    tester = MobileResponsiveTest()
    
    try:
        print("Starting Mobile Responsive Testing Demo")
        print("=" * 50)
        
        # Test responsive layout
        layout_results = tester.test_responsive_layout()
        
        # Test mobile navigation
        nav_results = tester.test_mobile_navigation()
        
        # Print summary
        print("\n" + "=" * 50)
        print("TESTING SUMMARY")
        print("=" * 50)
        
        for device, result in layout_results.items():
            status = result.get('status', 'UNKNOWN')
            print(f"{device}: {status}")
        
        print(f"\nMobile Navigation Test: {'PASS' if 'error' not in nav_results else 'FAIL'}")
        
        if nav_results.get('mobile_optimized'):
            print("✓ Page is mobile-optimized")
        else:
            print("! Page may not be fully mobile-optimized")
        
        if nav_results.get('touch_friendly'):
            print("✓ Elements are touch-friendly")
        else:
            print("! Elements may be too small for touch interaction")
    
    finally:
        tester.cleanup()

if __name__ == "__main__":
    mobile_responsive_testing_demo() 