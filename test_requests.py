import requests

url = "https://example.com"

response = requests.get(url)

print("Response:", response)
print("Status Code:", response.status_code)