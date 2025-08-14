"""
08_network_interception.py
Intermediate example: Network request interception with Playwright.
"""

from playwright.sync_api import sync_playwright

def network_interception_demo():
    """Demonstrates network request interception with Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Track network requests
        requests = []
        responses = []
        
        def handle_request(request):
            requests.append({
                'url': request.url,
                'method': request.method,
                'headers': dict(request.headers)
            })
            print(f"Request: {request.method} {request.url}")
        
        def handle_response(response):
            responses.append({
                'url': response.url,
                'status': response.status,
                'headers': dict(response.headers)
            })
            print(f"Response: {response.status} {response.url}")
        
        # Set up event listeners
        page.on("request", handle_request)
        page.on("response", handle_response)
        
        try:
            # Navigate to a page
            page.goto("https://www.google.com")
            
            # Wait for page to load completely
            page.wait_for_load_state("networkidle")
            
            # Print summary
            print(f"\nNetwork Summary:")
            print(f"Total requests: {len(requests)}")
            print(f"Total responses: {len(responses)}")
            
            # Filter by resource type
            image_requests = [r for r in requests if any(ext in r['url'] for ext in ['.png', '.jpg', '.gif', '.svg'])]
            js_requests = [r for r in requests if '.js' in r['url']]
            css_requests = [r for r in requests if '.css' in r['url']]
            
            print(f"Image requests: {len(image_requests)}")
            print(f"JavaScript requests: {len(js_requests)}")
            print(f"CSS requests: {len(css_requests)}")
            
            # Check response status codes
            status_codes = {}
            for response in responses:
                status = response['status']
                status_codes[status] = status_codes.get(status, 0) + 1
            
            print(f"\nResponse status codes:")
            for status, count in status_codes.items():
                print(f"  {status}: {count}")
                
        finally:
            browser.close()

if __name__ == "__main__":
    network_interception_demo() 