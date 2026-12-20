import requests

url = "https://example.com"

response = requests.get(url)

if response.status_code == 200:

    html = response.text

    print("HTML Content Successfully Retrieved")

    print(html)

else:
    print("Website Fetch Failed")