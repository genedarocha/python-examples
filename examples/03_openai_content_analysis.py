"""
03_openai_content_analysis.py
Intermediate example: Use OpenAI to analyze content from X.com trending topics.
"""

from playwright.sync_api import sync_playwright
import openai
import os
from dotenv import load_dotenv
import json

load_dotenv()

def analyze_x_content_with_ai():
    """Scrape X.com trending topics and analyze them with OpenAI."""
    
    # Initialize OpenAI client
    client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to X.com
            page.goto("https://x.com")
            page.wait_for_load_state("networkidle")
            
            # Try to find trending topics or popular content
            trending_topics = []
            
            # Look for trending sections (these selectors may need adjustment)
            try:
                # Wait for content to load
                page.wait_for_timeout(3000)
                
                # Try to find any text content that might be trending
                content_elements = page.locator("span, div").all()
                
                # Extract text from visible elements
                for element in content_elements[:20]:  # Limit to first 20 elements
                    try:
                        text = element.text_content()
                        if text and len(text.strip()) > 10 and len(text.strip()) < 100:
                            trending_topics.append(text.strip())
                    except:
                        continue
                
                # Remove duplicates and filter
                trending_topics = list(set(trending_topics))[:10]
                
                print(f"Found {len(trending_topics)} content pieces for analysis")
                
            except Exception as e:
                print(f"Error extracting content: {e}")
                # Use sample data if scraping fails
                trending_topics = [
                    "Technology trends in 2024",
                    "Climate change discussion",
                    "AI and machine learning",
                    "Social media impact",
                    "Digital transformation"
                ]
            
            # Analyze content with OpenAI
            if trending_topics:
                content_for_analysis = "\n".join(f"- {topic}" for topic in trending_topics)
                
                try:
                    response = client.chat.completions.create(
                        model="gpt-3.5-turbo",
                        messages=[
                            {
                                "role": "system", 
                                "content": "You are a social media content analyst. Analyze the following topics and provide insights about trends, sentiment, and themes."
                            },
                            {
                                "role": "user", 
                                "content": f"Analyze these topics from social media:\n{content_for_analysis}\n\nProvide:\n1. Main themes\n2. Sentiment analysis\n3. Trend predictions\n4. Content categories"
                            }
                        ],
                        max_tokens=500,
                        temperature=0.7
                    )
                    
                    analysis = response.choices[0].message.content
                    
                    print("\n" + "="*50)
                    print("AI CONTENT ANALYSIS")
                    print("="*50)
                    print(analysis)
                    
                    # Save analysis to file
                    analysis_data = {
                        "topics": trending_topics,
                        "analysis": analysis,
                        "timestamp": page.evaluate("new Date().toISOString()")
                    }
                    
                    with open("x_content_analysis.json", "w") as f:
                        json.dump(analysis_data, f, indent=2)
                    
                    print(f"\n✓ Analysis saved to x_content_analysis.json")
                    
                except Exception as e:
                    print(f"✗ OpenAI analysis failed: {e}")
                    print("Make sure OPENAI_API_KEY is set in your .env file")
            
            # Take screenshot
            page.screenshot(path="screenshots/x_content_scraping.png")
            print("Screenshot saved: x_content_scraping.png")
            
        except Exception as e:
            print(f"✗ Content analysis test failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    os.makedirs("screenshots", exist_ok=True)
    
    # Check if OpenAI API key is available
    if not os.getenv('OPENAI_API_KEY'):
        print("Warning: OPENAI_API_KEY not found in environment variables")
        print("Please add OPENAI_API_KEY=your_api_key to your .env file")
    
    analyze_x_content_with_ai() 