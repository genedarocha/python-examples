"""
12_parallel_testing.py
Advanced example: Parallel test execution with Playwright.
"""

from playwright.sync_api import sync_playwright
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

class PlaywrightTest:
    """Class to handle individual test execution."""
    
    def __init__(self, test_id, search_term, browser_type="chromium"):
        self.test_id = test_id
        self.search_term = search_term
        self.browser_type = browser_type
        self.results = {}
    
    def run_test(self):
        """Run a single test."""
        with sync_playwright() as p:
            try:
                # Select browser type
                if self.browser_type == "firefox":
                    browser = p.firefox.launch(headless=True)
                elif self.browser_type == "webkit":
                    browser = p.webkit.launch(headless=True)
                else:
                    browser = p.chromium.launch(headless=True)
                
                page = browser.new_page()
                
                print(f"Thread {self.test_id}: Starting test with '{self.search_term}' on {self.browser_type}")
                
                # Navigate and search
                page.goto("https://www.google.com")
                page.fill("input[name='q']", self.search_term)
                page.press("input[name='q']", "Enter")
                
                # Wait for results
                page.wait_for_selector("#search", timeout=10000)
                
                # Get results
                results_count = page.locator("h3").count()
                title = page.title()
                
                # Store results
                self.results = {
                    'test_id': self.test_id,
                    'search_term': self.search_term,
                    'browser_type': self.browser_type,
                    'results_count': results_count,
                    'page_title': title,
                    'status': 'PASS'
                }
                
                print(f"Thread {self.test_id}: Completed - Found {results_count} results")
                browser.close()
                
            except Exception as e:
                self.results = {
                    'test_id': self.test_id,
                    'search_term': self.search_term,
                    'browser_type': self.browser_type,
                    'error': str(e),
                    'status': 'FAIL'
                }
                print(f"Thread {self.test_id}: Failed - {e}")

def parallel_testing_demo():
    """Demonstrates parallel test execution with Playwright."""
    
    # Test scenarios
    test_scenarios = [
        (1, "Playwright Python", "chromium"),
        (2, "Web Automation", "firefox"),
        (3, "Browser Testing", "webkit"),
        (4, "Parallel Testing", "chromium"),
        (5, "E2E Testing", "firefox"),
        (6, "Test Automation", "webkit"),
        (7, "Playwright API", "chromium"),
        (8, "Cross Browser", "firefox")
    ]
    
    # Create test instances
    tests = [PlaywrightTest(test_id, search_term, browser_type) 
             for test_id, search_term, browser_type in test_scenarios]
    
    print("Starting parallel test execution...")
    start_time = time.time()
    
    # Execute tests in parallel using ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=4) as executor:
        # Submit all tests
        future_to_test = {executor.submit(test.run_test): test for test in tests}
        
        # Wait for completion
        for future in as_completed(future_to_test):
            test = future_to_test[future]
            try:
                future.result()  # This will raise an exception if the test failed
            except Exception as e:
                print(f"Test {test.test_id} generated an exception: {e}")
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    # Print results
    print(f"\nParallel execution completed in {execution_time:.2f} seconds")
    print("\nTest Results:")
    print("-" * 80)
    
    passed_tests = 0
    failed_tests = 0
    
    for test in tests:
        if test.results.get('status') == 'PASS':
            passed_tests += 1
            print(f"Test {test.results['test_id']}: PASS - "
                  f"'{test.results['search_term']}' on {test.results['browser_type']} "
                  f"found {test.results['results_count']} results")
        else:
            failed_tests += 1
            print(f"Test {test.results['test_id']}: FAIL - "
                  f"'{test.results['search_term']}' on {test.results['browser_type']} "
                  f"Error: {test.results.get('error', 'Unknown error')}")
    
    print(f"\nSummary: {passed_tests} passed, {failed_tests} failed")
    print(f"Success rate: {(passed_tests / len(tests)) * 100:.1f}%")

if __name__ == "__main__":
    parallel_testing_demo() 