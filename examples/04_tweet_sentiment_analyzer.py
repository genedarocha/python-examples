"""
04_tweet_sentiment_analyzer.py
Intermediate example: Analyze tweet sentiment using OpenAI and Playwright.
"""

from playwright.sync_api import sync_playwright
import openai
import os
from dotenv import load_dotenv
import json
import re

load_dotenv()

def analyze_tweet_sentiment():
    """Scrape tweets and analyze their sentiment using OpenAI."""
    
    client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to X.com
            page.goto("https://x.com")
            page.wait_for_load_state("networkidle")
            
            # Collect tweet-like content
            tweets = []
            
            try:
                # Wait for content to load
                page.wait_for_timeout(5000)
                
                # Look for text content that resembles tweets
                text_elements = page.locator("span, div[data-testid]").all()
                
                for element in text_elements:
                    try:
                        text = element.text_content()
                        if text and 20 <= len(text.strip()) <= 280:  # Tweet length range
                            # Filter out navigation elements and buttons
                            if not any(word in text.lower() for word in ['sign in', 'sign up', 'home', 'explore', 'notifications']):
                                tweets.append(text.strip())
                        
                        if len(tweets) >= 5:  # Limit to 5 tweets for analysis
                            break
                            
                    except:
                        continue
                
                # Remove duplicates
                tweets = list(set(tweets))[:5]
                
                print(f"Collected {len(tweets)} text samples for sentiment analysis")
                
            except Exception as e:
                print(f"Error collecting tweets: {e}")
                # Use sample tweets if scraping fails
                tweets = [
                    "Just had the most amazing coffee this morning! Perfect way to start the day ☕",
                    "Traffic is absolutely terrible today. Been stuck for 30 minutes 😤",
                    "Excited to announce our new product launch next week! 🚀",
                    "Really disappointed with the customer service experience today",
                    "Beautiful sunset tonight. Nature never fails to amaze me 🌅"
                ]
            
            # Analyze sentiment with OpenAI
            if tweets:
                sentiment_results = []
                
                for i, tweet in enumerate(tweets, 1):
                    try:
                        response = client.chat.completions.create(
                            model="gpt-3.5-turbo",
                            messages=[
                                {
                                    "role": "system",
                                    "content": "You are a sentiment analysis expert. Analyze the sentiment of social media posts and provide a detailed breakdown."
                                },
                                {
                                    "role": "user",
                                    "content": f"Analyze the sentiment of this social media post:\n\n\"{tweet}\"\n\nProvide:\n1. Overall sentiment (Positive/Negative/Neutral)\n2. Confidence score (0-100%)\n3. Key emotional indicators\n4. Brief explanation"
                                }
                            ],
                            max_tokens=200,
                            temperature=0.3
                        )
                        
                        analysis = response.choices[0].message.content
                        
                        sentiment_results.append({
                            "tweet": tweet,
                            "analysis": analysis
                        })
                        
                        print(f"\n--- TWEET {i} SENTIMENT ANALYSIS ---")
                        print(f"Tweet: {tweet}")
                        print(f"Analysis: {analysis}")
                        
                    except Exception as e:
                        print(f"Error analyzing tweet {i}: {e}")
                
                # Generate overall sentiment summary
                if sentiment_results:
                    all_tweets_text = "\n".join([f"{i+1}. {result['tweet']}" for i, result in enumerate(sentiment_results)])
                    
                    try:
                        summary_response = client.chat.completions.create(
                            model="gpt-3.5-turbo",
                            messages=[
                                {
                                    "role": "system",
                                    "content": "You are a social media analyst. Provide an overall sentiment summary of multiple social media posts."
                                },
                                {
                                    "role": "user",
                                    "content": f"Analyze the overall sentiment trends from these social media posts:\n\n{all_tweets_text}\n\nProvide:\n1. Overall sentiment distribution\n2. Common themes\n3. Emotional patterns\n4. Key insights"
                                }
                            ],
                            max_tokens=300,
                            temperature=0.5
                        )
                        
                        overall_summary = summary_response.choices[0].message.content
                        
                        print("\n" + "="*60)
                        print("OVERALL SENTIMENT SUMMARY")
                        print("="*60)
                        print(overall_summary)
                        
                        # Save results
                        results = {
                            "individual_analyses": sentiment_results,
                            "overall_summary": overall_summary,
                            "timestamp": page.evaluate("new Date().toISOString()"),
                            "total_tweets_analyzed": len(sentiment_results)
                        }
                        
                        with open("tweet_sentiment_analysis.json", "w") as f:
                            json.dump(results, f, indent=2)
                        
                        print(f"\n✓ Sentiment analysis saved to tweet_sentiment_analysis.json")
                        
                    except Exception as e:
                        print(f"Error generating overall summary: {e}")
            
            # Take screenshot
            page.screenshot(path="screenshots/x_tweet_sentiment.png")
            print("Screenshot saved: x_tweet_sentiment.png")
            
        except Exception as e:
            print(f"✗ Tweet sentiment analysis failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    os.makedirs("screenshots", exist_ok=True)
    
    if not os.getenv('OPENAI_API_KEY'):
        print("Warning: OPENAI_API_KEY not found in environment variables")
        print("Please add OPENAI_API_KEY=your_api_key to your .env file")
    
    analyze_tweet_sentiment() 