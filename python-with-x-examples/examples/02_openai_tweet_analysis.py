"""
02_openai_tweet_analysis.py
AI-powered example: Analyze X.com content with OpenAI.
"""

from playwright.sync_api import sync_playwright
import openai
import os
from dotenv import load_dotenv
import json

load_dotenv()

def analyze_tweets_with_ai():
    """Scrape X.com content and analyze with OpenAI."""
    
    client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            page.goto("https://x.com")
            page.wait_for_load_state("networkidle")
            
            # Sample tweets for analysis (since scraping real tweets requires auth)
            sample_tweets = [
                "Just launched our new AI product! Excited about the future 🚀",
                "Climate change is the biggest challenge of our time. We need action now.",
                "Working from home has changed everything. Better work-life balance!",
                "Cryptocurrency market is so volatile. Hard to predict anything.",
                "Amazing sunset today. Nature is beautiful 🌅"
            ]
            
            if os.getenv('OPENAI_API_KEY'):
                try:
                    # Analyze sentiment
                    response = client.chat.completions.create(
                        model="gpt-3.5-turbo",
                        messages=[
                            {
                                "role": "system",
                                "content": "You are a social media analyst. Analyze these tweets for sentiment, themes, and trends."
                            },
                            {
                                "role": "user",
                                "content": f"Analyze these social media posts:\n\n" + "\n".join([f"{i+1}. {tweet}" for i, tweet in enumerate(sample_tweets)]) + "\n\nProvide sentiment analysis and key themes."
                            }
                        ],
                        max_tokens=400
                    )
                    
                    analysis = response.choices[0].message.content
                    print("AI Analysis:")
                    print(analysis)
                    
                    # Save results
                    results = {
                        "tweets": sample_tweets,
                        "analysis": analysis,
                        "timestamp": page.evaluate("new Date().toISOString()")
                    }
                    
                    with open("tweet_analysis.json", "w") as f:
                        json.dump(results, f, indent=2)
                    
                    print("✓ Analysis saved to tweet_analysis.json")
                    
                except Exception as e:
                    print(f"OpenAI analysis failed: {e}")
            else:
                print("OpenAI API key not found. Set OPENAI_API_KEY in .env file")
            
        finally:
            browser.close()

if __name__ == "__main__":
    analyze_tweets_with_ai()
