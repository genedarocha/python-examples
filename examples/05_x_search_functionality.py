"""
05_x_search_functionality.py
Intermediate example: Test X.com search functionality and analyze results with AI.
"""

from playwright.sync_api import sync_playwright
import openai
import os
from dotenv import load_dotenv
import json
import time

load_dotenv()

def test_x_search_with_ai():
    """Test X.com search functionality and analyze results with OpenAI."""
    
    client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            # Navigate to X.com
            page.goto("https://x.com")
            page.wait_for_load_state("networkidle")
            
            # Test different search queries
            search_queries = [
                "artificial intelligence",
                "climate change",
                "technology trends",
                "social media"
            ]
            
            search_results = {}
            
            for query in search_queries:
                print(f"\n--- Testing search for: '{query}' ---")
                
                try:
                    # Look for search input
                    search_input = None
                    
                    # Try multiple selectors for search input
                    search_selectors = [
                        "input[placeholder*='Search']",
                        "input[data-testid='SearchBox_Search_Input']",
                        "input[aria-label*='Search']",
                        "input[type='search']"
                    ]
                    
                    for selector in search_selectors:
                        try:
                            search_input = page.locator(selector).first
                            if search_input.is_visible():
                                break
                        except:
                            continue
                    
                    if not search_input:
                        print(f"Search input not found for query: {query}")
                        continue
                    
                    # Clear and type search query
                    search_input.click()
                    search_input.clear()
                    search_input.fill(query)
                    search_input.press("Enter")
                    
                    # Wait for search results
                    page.wait_for_timeout(3000)
                    
                    # Collect search results
                    results_text = []
                    
                    try:
                        # Look for result elements
                        result_elements = page.locator("article, div[data-testid], span").all()
                        
                        for element in result_elements[:10]:  # Limit to 10 results
                            try:
                                text = element.text_content()
                                if text and 20 <= len(text.strip()) <= 200:
                                    if query.lower() in text.lower():
                                        results_text.append(text.strip())
                            except:
                                continue
                        
                        # Remove duplicates
                        results_text = list(set(results_text))[:5]
                        
                    except Exception as e:
                        print(f"Error collecting search results: {e}")
                        results_text = [f"Sample result for {query}"]
                    
                    search_results[query] = results_text
                    print(f"Found {len(results_text)} results for '{query}'")
                    
                    # Take screenshot
                    page.screenshot(path=f"screenshots/x_search_{query.replace(' ', '_')}.png")
                    
                    # Wait before next search
                    time.sleep(2)
                    
                except Exception as e:
                    print(f"Error searching for '{query}': {e}")
                    search_results[query] = []
            
            # Analyze search results with OpenAI
            if any(search_results.values()):
                try:
                    # Prepare data for analysis
                    analysis_data = []
                    for query, results in search_results.items():
                        if results:
                            analysis_data.append(f"Query: {query}")
                            for i, result in enumerate(results, 1):
                                analysis_data.append(f"  {i}. {result}")
                            analysis_data.append("")
                    
                    analysis_text = "\n".join(analysis_data)
                    
                    response = client.chat.completions.create(
                        model="gpt-3.5-turbo",
                        messages=[
                            {
                                "role": "system",
                                "content": "You are a search result analyst. Analyze search results from social media and provide insights about content quality, relevance, and trends."
                            },
                            {
                                "role": "user",
                                "content": f"Analyze these search results from X.com:\n\n{analysis_text}\n\nProvide:\n1. Search result quality assessment\n2. Content relevance analysis\n3. Trending topics identified\n4. Search functionality insights\n5. User engagement patterns"
                            }
                        ],
                        max_tokens=600,
                        temperature=0.7
                    )
                    
                    analysis = response.choices[0].message.content
                    
                    print("\n" + "="*60)
                    print("AI SEARCH RESULTS ANALYSIS")
                    print("="*60)
                    print(analysis)
                    
                    # Save analysis
                    results_data = {
                        "search_queries": list(search_queries),
                        "search_results": search_results,
                        "ai_analysis": analysis,
                        "timestamp": page.evaluate("new Date().toISOString()"),
                        "total_queries_tested": len(search_queries)
                    }
                    
                    with open("x_search_analysis.json", "w") as f:
                        json.dump(results_data, f, indent=2)
                    
                    print(f"\n✓ Search analysis saved to x_search_analysis.json")
                    
                except Exception as e:
                    print(f"✗ OpenAI analysis failed: {e}")
            
            # Test search functionality features
            print("\n--- Testing Search Features ---")
            
            # Test empty search
            try:
                search_input = page.locator("input[placeholder*='Search']").first
                search_input.click()
                search_input.clear()
                search_input.press("Enter")
                
                page.wait_for_timeout(2000)
                print("✓ Empty search test completed")
                
            except Exception as e:
                print(f"Error testing empty search: {e}")
            
            # Test special characters in search
            try:
                search_input = page.locator("input[placeholder*='Search']").first
                search_input.click()
                search_input.clear()
                search_input.fill("@#$%^&*()")
                search_input.press("Enter")
                
                page.wait_for_timeout(2000)
                print("✓ Special characters search test completed")
                
            except Exception as e:
                print(f"Error testing special characters search: {e}")
            
            print("✓ X.com search functionality test completed")
            
        except Exception as e:
            print(f"✗ Search functionality test failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    os.makedirs("screenshots", exist_ok=True)
    
    if not os.getenv('OPENAI_API_KEY'):
        print("Warning: OPENAI_API_KEY not found in environment variables")
        print("Please add OPENAI_API_KEY=your_api_key to your .env file")
    
    test_x_search_with_ai() 