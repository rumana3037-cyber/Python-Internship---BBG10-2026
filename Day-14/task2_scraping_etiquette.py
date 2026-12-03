import time
import requests

# --- Task 2: Loop through 3 URLs with a 2-second delay ---
print("--- Task 2 ---")
urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3",
]

for url in urls:
    response = requests.get(url)
    print(f"URL: {url} | Status Code: {response.status_code}")
    time.sleep(2)


# --- Task 3: GET request with a custom User-Agent ---
print("\n--- Task 3 ---")
headers = {
    "User-Agent": "MyStudyBot/1.0"
}

res = requests.get("https://httpbin.org/headers", headers=headers)
data = res.json()

print("Received User-Agent:", data["headers"]["User-Agent"])