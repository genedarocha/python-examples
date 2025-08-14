"""
03_form_handling.py
Basic example: Handling forms with Playwright.
"""

from playwright.sync_api import sync_playwright

def form_handling():
    """Demonstrates form handling with Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to a test form
            page.goto("https://httpbin.org/forms/post")
            
            # Fill form fields
            page.fill("input[name='custname']", "John Doe")
            page.fill("input[name='custtel']", "555-1234")
            page.fill("input[name='custemail']", "john@example.com")
            
            # Select radio button
            page.check("input[value='large']")
            
            # Select from dropdown
            page.select_option("select[name='size']", "medium")
            
            # Check checkbox
            page.check("input[name='topping'][value='bacon']")
            
            # Fill textarea
            page.fill("textarea[name='comments']", "This is a test comment")
            
            print("Form filled successfully!")
            
            # Optional: Submit the form (commented out to avoid actual submission)
            # page.click("input[type='submit']")
            
        finally:
            browser.close()

if __name__ == "__main__":
    form_handling() 