import requests
from bs4 import BeautifulSoup

# --- Task 1: Extract and print all link destinations ---
html_menu = """
<ul class="nav-links">
    <li><a href="/home">Home</a></li>
    <li><a href="/about">About Us</a></li>
    <li><a href="/contact">Contact</a></li>
</ul>
"""

soup1 = BeautifulSoup(html_menu, "html.parser")
links = soup1.find_all("a")

print("--- Task 1 ---")
for link in links:
    print(link["href"])


# --- Task 2: Live GET request to example.com ---
print("\n--- Task 2 ---")
url = "https://example.com"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url,headers=headers)
print("Status Code:",response.status_code)
print(response.text)
soup2 = BeautifulSoup(response.text, "html.parser")

# Main title text (<h1>)
h1_tag = soup2.find("h1")
print("Main Title:", h1_tag.text if h1_tag else "No <h1> tag found")

# Destination URL of the link on that page
a_tag = soup2.find("a")
print("Link Destination:", a_tag["href"] if a_tag else "No <a> tag found")