"""
18_web_scraping.py
Advanced example: Web scraping with Selenium and BeautifulSoup.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import time

def web_scraping_demo():
    """Demonstrates web scraping using Selenium and BeautifulSoup."""
    
    # Configure headless Chrome
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        print("Starting web scraping demo...")
        
        # Navigate to a news website (using BBC as example)
        driver.get("https://www.bbc.com/news")
        time.sleep(3)
        
        # Get page source and parse with BeautifulSoup
        page_source = driver.page_source
        soup = BeautifulSoup(page_source, 'html.parser')
        
        # Scrape news headlines
        headlines = []
        
        # Find headline elements (this selector may need adjustment based on current BBC structure)
        headline_elements = soup.find_all(['h3', 'h2'], class_=lambda x: x and 'headline' in x.lower() if x else False)
        
        # If the above doesn't work, try a more general approach
        if not headline_elements:
            headline_elements = soup.find_all(['h1', 'h2', 'h3'])[:10]  # Get first 10 headings
        
        for element in headline_elements[:5]:  # Limit to first 5 headlines
            if element.text.strip():
                headlines.append({
                    'headline': element.text.strip(),
                    'tag': element.name
                })
        
        # Print scraped data
        print(f"\nScraped {len(headlines)} headlines:")
        print("-" * 50)
        
        for i, item in enumerate(headlines, 1):
            print(f"{i}. {item['headline']}")
        
        # Save to CSV using pandas
        if headlines:
            df = pd.DataFrame(headlines)
            df.to_csv('scraped_headlines.csv', index=False)
            print(f"\nData saved to 'scraped_headlines.csv'")
        
        # Additional scraping using Selenium directly
        print("\nUsing Selenium to find elements directly:")
        
        # Find links
        links = driver.find_elements(By.TAG_NAME, "a")
        valid_links = [link.get_attribute('href') for link in links[:10] 
                      if link.get_attribute('href') and link.get_attribute('href').startswith('http')]
        
        print(f"Found {len(valid_links)} valid links")
        for i, link in enumerate(valid_links[:3], 1):
            print(f"{i}. {link}")
        
        # Get page metadata
        title = driver.title
        current_url = driver.current_url
        page_source_length = len(driver.page_source)
        
        print(f"\nPage Metadata:")
        print(f"Title: {title}")
        print(f"URL: {current_url}")
        print(f"Page source length: {page_source_length} characters")
        
    except Exception as e:
        print(f"Error during scraping: {e}")
        
    finally:
        driver.quit()
        print("\nWeb scraping demo completed!")

if __name__ == "__main__":
    web_scraping_demo() 