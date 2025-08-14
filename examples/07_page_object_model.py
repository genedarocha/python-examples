"""
07_page_object_model.py
Intermediate example: Page Object Model pattern with Playwright.
"""

from playwright.sync_api import sync_playwright

class GoogleHomePage:
    """Page Object for Google Home Page."""
    
    def __init__(self, page):
        self.page = page
        self.search_box = page.locator("input[name='q']")
        self.search_button = page.locator("input[name='btnK']")
    
    def navigate(self):
        """Navigate to Google home page."""
        self.page.goto("https://www.google.com")
        return self
    
    def search(self, query):
        """Perform a search."""
        self.search_box.fill(query)
        self.search_box.press("Enter")
        return GoogleResultsPage(self.page)

class GoogleResultsPage:
    """Page Object for Google Results Page."""
    
    def __init__(self, page):
        self.page = page
        self.results = page.locator("h3")
        self.search_box = page.locator("input[name='q']")
    
    def wait_for_results(self):
        """Wait for search results to load."""
        self.page.wait_for_selector("#search")
        return self
    
    def get_results_count(self):
        """Get number of search results."""
        return self.results.count()
    
    def get_result_titles(self):
        """Get titles of search results."""
        return [result.text_content() for result in self.results.all()]
    
    def search_again(self, query):
        """Perform another search from results page."""
        self.search_box.fill(query)
        self.search_box.press("Enter")
        return self

def page_object_model_demo():
    """Demonstrates Page Object Model pattern with Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            # Use Page Objects
            home_page = GoogleHomePage(page)
            home_page.navigate()
            
            # Perform search
            results_page = home_page.search("Playwright Python")
            results_page.wait_for_results()
            
            # Get results info
            results_count = results_page.get_results_count()
            result_titles = results_page.get_result_titles()
            
            print(f"Found {results_count} results")
            print("First 3 results:")
            for i, title in enumerate(result_titles[:3], 1):
                print(f"{i}. {title}")
            
            # Perform another search
            results_page.search_again("Page Object Model")
            results_page.wait_for_results()
            
            new_results_count = results_page.get_results_count()
            print(f"\nNew search found {new_results_count} results")
            
        finally:
            browser.close()

if __name__ == "__main__":
    page_object_model_demo() 