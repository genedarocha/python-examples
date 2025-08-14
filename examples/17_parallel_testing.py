"""
17_parallel_testing.py
Advanced example: Running Selenium tests in parallel using threading.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import threading
import time

class ParallelTest:
    """Class to handle parallel test execution."""
    
    def __init__(self, test_id, search_term):
        self.test_id = test_id
        self.search_term = search_term
        self.results = {}
    
    def run_test(self):
        """Run a single test in parallel."""
        # Configure headless Chrome for parallel execution
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        try:
            print(f"Thread {self.test_id}: Starting test with search term '{self.search_term}'")
            
            # Navigate and search
            driver.get("https://www.google.com")
            search_box = driver.find_element(By.NAME, "q")
            search_box.send_keys(self.search_term)
            search_box.submit()
            
            time.sleep(3)
            
            # Get results
            results = driver.find_elements(By.CSS_SELECTOR, "h3")
            result_count = len(results)
            
            # Store results
            self.results = {
                'test_id': self.test_id,
                'search_term': self.search_term,
                'result_count': result_count,
                'page_title': driver.title,
                'status': 'PASS' if result_count > 0 else 'FAIL'
            }
            
            print(f"Thread {self.test_id}: Completed - Found {result_count} results")
            
        except Exception as e:
            self.results = {
                'test_id': self.test_id,
                'search_term': self.search_term,
                'error': str(e),
                'status': 'ERROR'
            }
            print(f"Thread {self.test_id}: Error - {e}")
            
        finally:
            driver.quit()

def parallel_testing_demo():
    """Demonstrates parallel test execution."""
    
    # Test data
    test_cases = [
        (1, "Python Selenium"),
        (2, "Web Automation"),
        (3, "Browser Testing"),
        (4, "Parallel Testing"),
        (5, "WebDriver Python")
    ]
    
    # Create test instances
    tests = [ParallelTest(test_id, search_term) for test_id, search_term in test_cases]
    
    # Create and start threads
    threads = []
    start_time = time.time()
    
    print("Starting parallel test execution...")
    
    for test in tests:
        thread = threading.Thread(target=test.run_test)
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    # Print results
    print(f"\nParallel execution completed in {execution_time:.2f} seconds")
    print("\nTest Results:")
    print("-" * 60)
    
    for test in tests:
        if 'error' in test.results:
            print(f"Test {test.results['test_id']}: {test.results['status']} - {test.results['error']}")
        else:
            print(f"Test {test.results['test_id']}: {test.results['status']} - "
                  f"'{test.results['search_term']}' found {test.results['result_count']} results")

if __name__ == "__main__":
    parallel_testing_demo() 