## project Name: Website Contact Information Extractor

## Student and project

Batch: Batch-BBG10(TYBCA Internship-Digol Technology)
Student: Vahora Rumana Juber Bhai
Enrollment id: 2024015040
Project type: Authorized public-data extraction

## Purpose and expected result:
The tool collects business contact details that are publicly listed on websites the user is authorized to inspect.
It can find email addresses, phone numbers, and contact-page links and export the results for review.
It should collect only relevant public business information and respect site rules.

## Main features:
    -Accept any user-provided public website URL or comma-separated URLs.
    -Find visible email addresses, phone numbers, and contact-page links.
    -Normalize whitespace and remove duplicate results.
    -Keep the page URL where each item was found.
    -Display extracted results and automatically export all records to CSV

## Other Features:
    -Domain Allow-List Validation: Automatically checks whether a submitted URL belongs to an approved domain scope before  
                                   sending any network request, preventing unauthorized crawling.
    ​-Relative-to-Absolute URL Resolution: Converts relative contact-page links (such as /contact or /about) into complete,
                                          clickable URLs using urllib.parse.  
    ​-Graceful Error & Limitation Reporting: Clearly notifies the user when a page is unavailable due to network/timeout 
                                            errors or when no contact patterns are found (such as on JavaScript-rendered pages).
    ​-Unverified Match Tagging: Marks all regex-matched emails and phone numbers as unverified by default so users can 
                               inspect and drop false positives before exporting.


## Research:


A website contact information extractor automates collecting publicly listed details—such as emails, phone numbers, physical addresses, team names, and social media links—from web pages.

 ​--> Problem Statement:

​    Collecting publicly listed business contact details—such as email addresses, phone numbers, and contact-page 
    links—manually from multiple websites is a slow and repetitive process. Manual copying and pasting increases the risk of human error, inconsistent formatting, and duplicate records.

 --> Purpose and Expected Result:

    ​The Website Contact Information Extractor is a Python-based tool designed to collect publicly available business contact information from websites that the user is authorized to inspect. The tool scans a user-provided website or a small approved list of pages, detects visible email addresses, phone numbers, and contact-page links, allows the user to review the extracted results, and exports verified records into a clean CSV file while strictly respecting site rules.

 --> Key Benefits:
    ​Time Efficiency: Automates the scanning of web pages and extraction of contact details, significantly 
                     reducing manual effort.  
    ​Source Traceability: Records the exact source page URL alongside every extracted item so the user can verify where 
                         each contact detail originated.  
    ​Data Consistency & Deduplication: Normalizes extra whitespace and removes duplicate entries to produce clean, 
                                      structured, spreadsheet-ready CSV output.  
    ​Human-in-the-Loop Verification: Displays a preview of pattern-matched results before exporting so the user can filter 
                                    out false matches and ensure high data accuracy.  
    ​Controlled & Ethical Operation: Operates strictly within an approved domain allow-list with low request rates and 
                                    clear identification.


## References:

    1. YOUTUBE Reference:
        (I)Extracting EMAILS and PHONES from website contacts | Python Requests BeautifulSoup Regex (Channel: Data  Engineering)
        http://www.youtube.com/watch?v=qdFvlo0dxfg
        ​(II)How to extract emails from a web page in Python (Channel: Asim Code)
        http://www.youtube.com/watch?v=vrQhbrB456U
        ​(III)How to Effectively Use BeautifulSoup in Python to Extract Emails from HTML Elements (Channel: vlogize)
        http://www.youtube.com/watch?v=XcnZg5LO7bc

    2. GitHub Reference Links: 
        ​(I)BeautifulSoup Official Source Repository (GitHub Mirror / PyPI):
        https://pypi.org/project/beautifulsoup4/
        ​(II)Requests Official GitHub Repository:
        https://github.com/psf/requests