from crawler import fetch_page, crawl_pages
from requests.exceptions import Timeout

# Single Page Testing

url = "https://example.com"

html = fetch_page(url)

if html is not None:
    print("Single Page Test Passed")
else:
    print("Single Page Test Failed")


# Multi Page Testing

urls = [
    "https://example.com",
    "https://www.iana.org",
    "https://www.python.org"
]

results = crawl_pages(urls)

print("\nCrawling Results:")

for url, html in results.items():

    if html is not None:
        print(url, "SUCCESS")
    else:
        print(url, "FAILED")
        # Test 3: Invalid URL

print("\nTesting Invalid URL:")

html = fetch_page("https://this-website-does-not-exist-12345.com")

if html is None:
    print("Invalid URL Test Passed")
else:
    print("Invalid URL Test Failed")
   # Test 4: Timeout Testing

from unittest.mock import patch
import requests

print("\nTesting Timeout:")

with patch("crawler.requests.get") as mock_get:

    mock_get.side_effect = requests.exceptions.Timeout

    html = fetch_page("https://example.com")

    if html is None:
        print("Timeout Test Passed")
    else:
        print("Timeout Test Failed")