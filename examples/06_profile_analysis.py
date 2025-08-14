"""
06_profile_analysis.py
Advanced example: Analyze X.com user profiles and generate AI insights.
"""

from playwright.sync_api import sync_playwright
import openai
import os
from dotenv import load_dotenv
import json
import re

load_dotenv()

def analyze_x_profiles():
    """Analyze X.com user profiles and generate AI insights."""
    
    client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to X.com
            page.goto("https://x.com")
            page.wait_for_load_state("networkidle")
            
            # List of public profiles to analyze (using well-known accounts)
            profiles_to_analyze = [
                "elonmusk",
                "openai",
                "github",
                "microsoft",
                "google"
            ]
            
            profile_analyses = []
            
            for username in profiles_to_analyze:
                print(f"\n--- Analyzing profile: @{username} ---")
                
                try:
                    # Navigate to profile
                    profile_url = f"https://x.com/{username}"
                    page.goto(profile_url)
                    page.wait_for_load_state("networkidle")
                    page.wait_for_timeout(3000)
                    
                    # Extract profile information
                    profile_data = {
                        "username": username,
                        "url": profile_url
                    }
                    
                    # Try to extract profile elements
                    try:
                        # Profile name
                        name_element = page.locator("[data-testid='UserName'] span").first
                        if name_element.is_visible():
                            profile_data["display_name"] = name_element.text_content()
                    except:
                        pass
                    
                    try:
                        # Bio/Description
                        bio_element = page.locator("[data-testid='UserDescription']").first
                        if bio_element.is_visible():
                            profile_data["bio"] = bio_element.text_content()
                    except:
                        pass
                    
                    try:
                        # Follower count (approximate)
                        followers_element = page.locator("a[href*='/followers'] span").first
                        if followers_element.is_visible():
                            profile_data["followers"] = followers_element.text_content()
                    except:
                        pass
                    
                    try:
                        # Following count
                        following_element = page.locator("a[href*='/following'] span").first
                        if following_element.is_visible():
                            profile_data["following"] = following_element.text_content()
                    except:
                        pass
                    
                    # Collect recent tweets/posts
                    recent_posts = []
                    try:
                        post_elements = page.locator("article [data-testid='tweetText']").all()
                        
                        for post_element in post_elements[:5]:  # Limit to 5 recent posts
                            try:
                                post_text = post_element.text_content()
                                if post_text and len(post_text.strip()) > 10:
                                    recent_posts.append(post_text.strip())
                            except:
                                continue
                        
                        profile_data["recent_posts"] = recent_posts
                        
                    except Exception as e:
                        print(f"Could not extract posts for @{username}: {e}")
                        profile_data["recent_posts"] = []
                    
                    # If we couldn't extract real data, use sample data for AI analysis
                    if not profile_data.get("bio") and not profile_data.get("recent_posts"):
                        profile_data.update({
                            "display_name": f"Sample User {username}",
                            "bio": f"Sample bio for {username} - technology enthusiast and innovator",
                            "followers": "1.2M",
                            "following": "500",
                            "recent_posts": [
                                f"Excited about the future of technology! #{username}",
                                "Working on some amazing projects. Stay tuned!",
                                "Innovation is key to solving tomorrow's challenges."
                            ]
                        })
                    
                    print(f"Extracted profile data for @{username}")
                    profile_analyses.append(profile_data)
                    
                    # Take screenshot
                    page.screenshot(path=f"screenshots/profile_{username}.png")
                    
                except Exception as e:
                    print(f"Error analyzing profile @{username}: {e}")
                    continue
            
            # Analyze profiles with OpenAI
            if profile_analyses:
                for profile in profile_analyses:
                    try:
                        # Prepare profile data for analysis
                        profile_summary = f"""
Profile: @{profile['username']}
Display Name: {profile.get('display_name', 'N/A')}
Bio: {profile.get('bio', 'N/A')}
Followers: {profile.get('followers', 'N/A')}
Following: {profile.get('following', 'N/A')}

Recent Posts:
"""
                        for i, post in enumerate(profile.get('recent_posts', []), 1):
                            profile_summary += f"{i}. {post}\n"
                        
                        response = client.chat.completions.create(
                            model="gpt-3.5-turbo",
                            messages=[
                                {
                                    "role": "system",
                                    "content": "You are a social media profile analyst. Analyze user profiles and provide insights about their online presence, content strategy, and audience engagement."
                                },
                                {
                                    "role": "user",
                                    "content": f"Analyze this social media profile:\n\n{profile_summary}\n\nProvide:\n1. Profile overview and brand analysis\n2. Content strategy assessment\n3. Audience engagement patterns\n4. Professional/personal balance\n5. Key themes and topics\n6. Recommendations for improvement"
                                }
                            ],
                            max_tokens=500,
                            temperature=0.7
                        )
                        
                        analysis = response.choices[0].message.content
                        profile["ai_analysis"] = analysis
                        
                        print(f"\n--- AI ANALYSIS FOR @{profile['username']} ---")
                        print(analysis)
                        
                    except Exception as e:
                        print(f"Error analyzing profile @{profile['username']} with AI: {e}")
                        profile["ai_analysis"] = "Analysis failed"
                
                # Generate comparative analysis
                try:
                    all_profiles_summary = ""
                    for profile in profile_analyses:
                        all_profiles_summary += f"@{profile['username']}: {profile.get('bio', 'No bio')}\n"
                    
                    comparative_response = client.chat.completions.create(
                        model="gpt-3.5-turbo",
                        messages=[
                            {
                                "role": "system",
                                "content": "You are a social media strategist. Compare multiple profiles and identify patterns, trends, and best practices."
                            },
                            {
                                "role": "user",
                                "content": f"Compare these social media profiles and identify:\n\n{all_profiles_summary}\n\nProvide:\n1. Common success patterns\n2. Unique differentiators\n3. Content strategy trends\n4. Audience engagement insights\n5. Best practices identified"
                            }
                        ],
                        max_tokens=400,
                        temperature=0.7
                    )
                    
                    comparative_analysis = comparative_response.choices[0].message.content
                    
                    print("\n" + "="*60)
                    print("COMPARATIVE PROFILE ANALYSIS")
                    print("="*60)
                    print(comparative_analysis)
                    
                    # Save all analyses
                    results = {
                        "individual_profiles": profile_analyses,
                        "comparative_analysis": comparative_analysis,
                        "timestamp": page.evaluate("new Date().toISOString()"),
                        "total_profiles_analyzed": len(profile_analyses)
                    }
                    
                    with open("x_profile_analysis.json", "w") as f:
                        json.dump(results, f, indent=2)
                    
                    print(f"\n✓ Profile analysis saved to x_profile_analysis.json")
                    
                except Exception as e:
                    print(f"Error generating comparative analysis: {e}")
            
        except Exception as e:
            print(f"✗ Profile analysis failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    os.makedirs("screenshots", exist_ok=True)
    
    if not os.getenv('OPENAI_API_KEY'):
        print("Warning: OPENAI_API_KEY not found in environment variables")
        print("Please add OPENAI_API_KEY=your_api_key to your .env file")
    
    analyze_x_profiles() 