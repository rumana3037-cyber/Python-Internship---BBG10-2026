import os
import re
import time
from datetime import datetime
from urllib.parse import urlparse, urljoin
import requests
from bs4 import BeautifulSoup
import pandas as pd

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 BatchBBG10-ContactExtractor/1.0"
}

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_REGEX = re.compile(r"(?:\+\d{1,3}[\s.-]?)?(?:\(\d{2,5}\)[\s.-]?|\d{2,5}[\s.-])\d{3,5}(?:[\s.-]\d{3,5})?")
CONTACT_KEYWORDS = ("contact", "about", "support", "reach", "connect", "help")


def normalize_whitespace(text: str) -> str:
    """Collapse extra spaces and newlines into single spaces."""
    return " ".join(text.split()).strip()


def is_allowed_url(url: str) -> bool:
    """Validate that the input is a properly formatted http or https URL."""
    parsed = urlparse(url)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)

def fetch_page(url: str, timeout: int = 10) -> str | None:
    """Fetch a public web page using a timeout and clear User-Agent header."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=timeout)
        if response.status_code == 200:
            return response.text
        print(f"[Error] Page unavailable (HTTP Status {response.status_code}): {url}")
        return None
    except requests.RequestException as err:
        print(f"[Network Error] Could not access {url}: {err}")
        return None


def extract_contacts(html: str, source_url: str) -> list[dict]:
    """Parse HTML to extract visible emails, phone numbers, and contact-page links."""
    soup = BeautifulSoup(html, "html.parser")
    records = []

    # 1. Extract contact links, mailto:, and tel: from anchor (<a>) tags
    for tag in soup.find_all("a", href=True):
        href = tag["href"].strip()
        link_text = normalize_whitespace(tag.get_text())

        if href.lower().startswith("mailto:"):
            email = normalize_whitespace(href.split(":", 1)[1].split("?")[0])
            if EMAIL_REGEX.fullmatch(email):
                records.append({
                    "type": "Email",
                    "value": email,
                    "source_url": source_url,
                    "status": "Unverified",
                })
        elif href.lower().startswith("tel:"):
            phone = normalize_whitespace(href.split(":", 1)[1])
            records.append({
                "type": "Phone",
                "value": phone,
                "source_url": source_url,
                "status": "Unverified",
            })
        else:
            # Resolve relative links against the source URL
            full_url = urljoin(source_url, href)
            combined = f"{href.lower()} {link_text.lower()}"
            if any(word in combined for word in CONTACT_KEYWORDS):
                records.append({
                    "type": "Contact Link",
                    "value": full_url,
                    "source_url": source_url,
                    "status": "Unverified",
                })

    # 2. Remove hidden tags and extract emails and phone numbers from visible text
    for hidden in soup(["script", "style", "noscript"]):
        hidden.decompose()

    visible_text = normalize_whitespace(soup.get_text(separator=" "))

    for email in EMAIL_REGEX.findall(visible_text):
        records.append({
            "type": "Email",
            "value": normalize_whitespace(email),
            "source_url": source_url,
            "status": "Unverified",
        })
    for phone in PHONE_REGEX.findall(visible_text):
        cleaned_phone = normalize_whitespace(phone)
        digits_only = re.sub(r"\D", "", cleaned_phone)
        if 7 <= len(digits_only) <= 15:
            records.append({
                "type": "Phone",
                "value": cleaned_phone,
                "source_url": source_url,
                "status": "Unverified",
            })

    return records


def deduplicate_records(records: list[dict]) -> pd.DataFrame:
    """Remove duplicate contact entries while preserving distinct source URLs."""
    if not records:
        return pd.DataFrame(columns=["type", "value", "source_url", "status"])
    df = pd.DataFrame(records)
    df.drop_duplicates(subset=["type", "value", "source_url"], inplace=True)
    df.reset_index(drop=True, inplace=True)
    return df


def save_csv_safely(df: pd.DataFrame, output_dir: str = "output", filename: str = "extracted_contacts.csv"):
    """Export records to CSV without silently overwriting existing files."""
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)

    if os.path.exists(filepath):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(output_dir, f"extracted_contacts_{timestamp}.csv")

    df.to_csv(filepath, index=False, encoding="utf-8")
    print(f"\n[Success] {len(df)} approved record(s) exported to '{filepath}'!")


def display_and_export(df: pd.DataFrame):
    """Display extracted matches and export all records directly to CSV."""
    print("\n--- Extracted Contact Results ---")
    for idx, row in df.iterrows():
        print(f"[{idx}] {row['type']} | {row['value']} | Source: {row['source_url']}")

    df["status"] = "Approved"
    save_csv_safely(df)


def main():
    print("=== Website Contact Information Extractor ===")
    print("\nEnter one URL or multiple URLs separated by commas:")
    raw_input = input("URL(s): ").strip()

    if not raw_input:
        print("[Error] No URL entered. Exiting without creating any output file.")
        return

    urls = [u.strip() for u in raw_input.split(",") if u.strip()]
    all_records = []

    for index, url in enumerate(urls):
        if not is_allowed_url(url):
            print(f"[Invalid URL] '{url}' must start with http:// or https://")
            continue

        print(f"\nFetching ({index + 1}/{len(urls)}): {url}")
        html = fetch_page(url)
        if html is None:
            continue

        found = extract_contacts(html, url)
        if not found:
            print(f"[Info] No contact patterns found on {url}.")
            print("Note: If contacts are loaded dynamically via JavaScript, static HTML parsing cannot see them.")
        else:
            all_records.extend(found)

        # Maintain a low request rate between multiple URLs
        if index < len(urls) - 1:
            time.sleep(1)

    clean_df = deduplicate_records(all_records)
    if clean_df.empty:
        print("\nNo valid contact details were extracted from the provided URL(s).")
        return

    display_and_export(clean_df)


if __name__ == "__main__":
    main()