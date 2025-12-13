import requests
import json

# 1. The Target URL (GitHub's public API)
url = "https://api.github.com/events"

print(f"Connecting to {url}...")

# 2. Make the Request (GET)
response = requests.get(url)

# 3. Check the Status Code (200 = OK, 404 = Not Found, 500 = Server Error)
print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    # 4. Parse the JSON data
    data = response.json()
    
    # Get the first event type from the huge list
    first_event = data[0]['type']
    actor = data[0]['actor']['login']
    
    print(f"Latest Event: {first_event}")
    print(f"User: {actor}")
else:
    print("Failed to connect!")