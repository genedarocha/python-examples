"""
11_file_downloads.py
Intermediate example: Handling file downloads with Playwright.
"""

from playwright.sync_api import sync_playwright
import os

def file_downloads_demo():
    """Demonstrates file download handling with Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            # Create downloads directory
            os.makedirs("downloads", exist_ok=True)
            
            # Navigate to a page with downloadable files
            page.goto("https://file-examples.com/storage/fe68c9c3d4e6ac3d7b7b7a8/2017/10/file_example_PDF_500_kB.pdf")
            
            # Set up download handling
            with page.expect_download() as download_info:
                # This will trigger a download
                page.goto("https://file-examples.com/storage/fe68c9c3d4e6ac3d7b7b7a8/2017/10/file_example_PDF_500_kB.pdf")
            
            download = download_info.value
            
            # Get download info
            print(f"Download started: {download.suggested_filename}")
            print(f"Download URL: {download.url}")
            
            # Save the download
            download_path = os.path.join("downloads", download.suggested_filename)
            download.save_as(download_path)
            
            print(f"File saved to: {download_path}")
            
            # Verify file exists and get size
            if os.path.exists(download_path):
                file_size = os.path.getsize(download_path)
                print(f"Downloaded file size: {file_size} bytes")
                print("✓ Download completed successfully")
            else:
                print("✗ Download failed")
            
            # Alternative method: Direct download using requests
            print("\nTesting direct download via API:")
            
            # Use Playwright's request context for direct download
            response = page.request.get("https://file-examples.com/storage/fe68c9c3d4e6ac3d7b7b7a8/2017/10/file_example_PDF_500_kB.pdf")
            
            if response.ok:
                # Save response body to file
                direct_download_path = "downloads/direct_download.pdf"
                with open(direct_download_path, "wb") as f:
                    f.write(response.body())
                
                file_size = os.path.getsize(direct_download_path)
                print(f"Direct download completed: {file_size} bytes")
                print("✓ Direct download successful")
            
        except Exception as e:
            print(f"Download test failed: {e}")
            
        finally:
            browser.close()

if __name__ == "__main__":
    file_downloads_demo() 