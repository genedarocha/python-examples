"""
10_api_testing.py
Intermediate example: API testing with Playwright.
"""

from playwright.sync_api import sync_playwright
import json

def api_testing_demo():
    """Demonstrates API testing capabilities with Playwright."""
    with sync_playwright() as p:
        # Create a request context (no browser needed for API testing)
        request_context = p.request.new_context()
        
        try:
            print("Testing REST API endpoints...")
            
            # Test GET request
            print("\n1. Testing GET request:")
            response = request_context.get("https://jsonplaceholder.typicode.com/posts/1")
            
            print(f"Status: {response.status}")
            print(f"Headers: {dict(response.headers)}")
            
            if response.ok:
                data = response.json()
                print(f"Response data: {json.dumps(data, indent=2)}")
            
            # Test POST request
            print("\n2. Testing POST request:")
            post_data = {
                "title": "Test Post",
                "body": "This is a test post created with Playwright",
                "userId": 1
            }
            
            response = request_context.post(
                "https://jsonplaceholder.typicode.com/posts",
                data=post_data
            )
            
            print(f"Status: {response.status}")
            if response.ok:
                data = response.json()
                print(f"Created post ID: {data.get('id')}")
            
            # Test PUT request
            print("\n3. Testing PUT request:")
            put_data = {
                "id": 1,
                "title": "Updated Test Post",
                "body": "This post has been updated",
                "userId": 1
            }
            
            response = request_context.put(
                "https://jsonplaceholder.typicode.com/posts/1",
                data=put_data
            )
            
            print(f"Status: {response.status}")
            if response.ok:
                data = response.json()
                print(f"Updated post title: {data.get('title')}")
            
            # Test DELETE request
            print("\n4. Testing DELETE request:")
            response = request_context.delete("https://jsonplaceholder.typicode.com/posts/1")
            print(f"Status: {response.status}")
            
            # Test with headers and authentication
            print("\n5. Testing with custom headers:")
            headers = {
                "Authorization": "Bearer fake-token",
                "Content-Type": "application/json"
            }
            
            response = request_context.get(
                "https://jsonplaceholder.typicode.com/posts",
                headers=headers
            )
            
            print(f"Status: {response.status}")
            print(f"Response length: {len(response.json())} posts")
            
            # Test error handling
            print("\n6. Testing error handling:")
            response = request_context.get("https://jsonplaceholder.typicode.com/posts/999999")
            print(f"Status: {response.status}")
            print(f"Not found test: {'PASS' if response.status == 404 else 'FAIL'}")
            
        finally:
            request_context.dispose()

if __name__ == "__main__":
    api_testing_demo() 