

import requests
import json

# 1. The Target URL (GitHub's public API)
# url = "https://google.com"
url = "https://google.com/batman"

print(f"Connecting to {url}...")

# 2. Make the Request (GET)
response = requests.get(url)

# 3. Check the Status Code (200 = OK, 404 = Not Found, 500 = Server Error)
print(f"Status Code: {response.status_code}")

if response.status_code == 200:

    print("Successfully connected to Google!")
    
else:
    print("Failed to connect!")
    now=__import__('datetime').datetime.now()
    print(f"Time of failure: {now}")
    with open("error_log.txt", "a") as f:
        f.write(f"{now} - Failed to connect to {url} with status code {response.status_code}\n")