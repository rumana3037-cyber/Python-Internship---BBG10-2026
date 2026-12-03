from bs4 import BeautifulSoup

# --- Task 1: Parse profile card by ID and class name ---
html_content = """
<div class="profile-card">
    <h2 id="name">Aman Gupta</h2>
    <p class="role">Software Engineer</p>
    <p class="location">Pune, India</p>
</div>
"""

soup1 = BeautifulSoup(html_content, "html.parser")

# Search by ID
name = soup1.find(id="name").text
# Search by class name
role = soup1.find(class_="role").text

print("--- Task 1 ---")
print("Name:", name)
print("Role:", role)


# --- Task 2: Extract and print all elements with class "topic" ---
html_page = """
<html>
    <head><title>Course Syllabus</title></head>
    <body>
        <h3 class="section-title">Week 1 Topics</h3>
        <p class="topic">Basic Syntax</p>
        <p class="topic">Data Structures</p>
        <h3 class="section-title">Week 2 Topics</h3>
        <p class="topic">File I/O</p>
        <p class="topic">Web Scraping</p>
    </body>
</html>
"""

soup2 = BeautifulSoup(html_page, "html.parser")

topics = soup2.find_all(class_="topic")

print("\n--- Task 2 ---")
for topic in topics:
    print(topic.text)