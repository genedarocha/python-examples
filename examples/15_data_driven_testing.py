"""
15_data_driven_testing.py
Advanced example: Data-driven testing using CSV files.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import csv
import time
import os

def create_test_data():
    """Create sample test data CSV file."""
    test_data = [
        ["search_term", "expected_result_count"],
        ["Python", 10],
        ["Selenium", 8],
        ["WebDriver", 5],
        ["Automation", 12]
    ]
    
    with open("test_data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(test_data)

def data_driven_testing():
    """Demonstrates data-driven testing with Selenium."""
    # Create test data file
    create_test_data()
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        # Read test data from CSV
        with open("test_data.csv", "r") as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                search_term = row["search_term"]
                expected_count = int(row["expected_result_count"])
                
                print(f"\nTesting search term: {search_term}")
                
                # Navigate to Google
                driver.get("https://www.google.com")
                
                # Perform search
                search_box = driver.find_element(By.NAME, "q")
                search_box.clear()
                search_box.send_keys(search_term)
                search_box.submit()
                
                time.sleep(3)
                
                # Count results
                results = driver.find_elements(By.CSS_SELECTOR, "h3")
                actual_count = len(results)
                
                # Validate results
                if actual_count >= expected_count:
                    print(f"✓ PASS: Found {actual_count} results (expected >= {expected_count})")
                else:
                    print(f"✗ FAIL: Found {actual_count} results (expected >= {expected_count})")
                
    finally:
        driver.quit()
        # Clean up test data file
        if os.path.exists("test_data.csv"):
            os.remove("test_data.csv")

if __name__ == "__main__":
    data_driven_testing() 