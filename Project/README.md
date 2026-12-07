# Website Contact Information Extractor

## 1. What Does It Do?
The *Website Contact Information Extractor* is a Python CLI tool designed to extract publicly listed business contact details—including *email addresses, **phone numbers, and **contact-page links*—from authorized websites.

### Main Features
- Accepts a single URL or a comma-separated list of approved web pages.
- Enforces an explicit domain allow-list (ALLOWED_DOMAINS) to prevent unauthorized crawling.
- Resolves relative contact links (e.g., /contact) into full URLs using urllib.parse.
- Normalizes whitespace and deduplicates repeated entries while preserving each distinct source_url.
- Tags regex matches as Unverified for human review before exporting approved records to CSV without silently overwriting existing files.

---

## 2. Requirements
- **Python Version:** Python 3.10 or higher
- *External Libraries:*
  - requests (HTTP page retrieval with timeout and custom User-Agent)
  - beautifulsoup4 (HTML parsing and visible text extraction)
  - pandas (Data deduplication and CSV export)
- *Standard Libraries Used:* re, urllib.parse, os, time, datetime

---

## 3. Installation
Run the following commands inside the Project directory using Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt