"""
InternCircle Project 04: Web Scraper for Headlines & Quotes

Scrapes the public practice website https://quotes.toscrape.com,
collects quote text, authors, and tags, then saves the results as
quotes.json and quotes.txt.
"""

import json
import time
from collections import Counter
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "InternCircle-Learning-Project/1.0 (educational scraper)"
}
TIMEOUT = 10
REQUEST_DELAY = 1
MAX_PAGES = 10  # The practice site has a limited number of pages.


def fetch_page(session, url):
    """Download one page and return its HTML, or None if it fails."""
    try:
        response = session.get(
            url,
            headers=HEADERS,
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.text
    except requests.exceptions.Timeout:
        print(f"Timeout while connecting to: {url}")
    except requests.exceptions.HTTPError as error:
        print(f"HTTP error while fetching {url}: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Network error while fetching {url}: {error}")
    return None


def extract_quotes(html):
    """Extract quote text, author, and tags from one HTML page."""
    soup = BeautifulSoup(html, "html.parser")
    page_quotes = []

    for quote_box in soup.select("div.quote"):
        text_element = quote_box.select_one("span.text")
        author_element = quote_box.select_one("small.author")

        # Check elements before calling get_text(), as page structure can change.
        if text_element is None or author_element is None:
            continue

        page_quotes.append({
            "text": text_element.get_text(strip=True),
            "author": author_element.get_text(strip=True),
            "tags": [
                tag.get_text(strip=True)
                for tag in quote_box.select("a.tag")
            ]
        })

    return page_quotes, soup


def scrape_quotes():
    """Scrape multiple pages, following the Next link when available."""
    all_quotes = []
    current_url = BASE_URL
    page_number = 0

    with requests.Session() as session:
        while current_url and page_number < MAX_PAGES:
            page_number += 1
            print(f"Scraping page {page_number}: {current_url}")

            html = fetch_page(session, current_url)
            if html is None:
                print("Stopping because the page could not be downloaded.")
                break

            page_quotes, soup = extract_quotes(html)
            all_quotes.extend(page_quotes)
            print(f"  Found {len(page_quotes)} quotes on this page.")

            next_link = soup.select_one("li.next a")
            if next_link and next_link.get("href"):
                current_url = urljoin(current_url, next_link["href"])
                if page_number < MAX_PAGES:
                    time.sleep(REQUEST_DELAY)
            else:
                current_url = None

    return all_quotes


def save_json(quotes, filename="quotes.json"):
    """Save quote records as readable JSON."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=2, ensure_ascii=False)


def save_text(quotes, filename="quotes.txt"):
    """Save quote records in a human-readable text format."""
    with open(filename, "w", encoding="utf-8") as file:
        for number, quote in enumerate(quotes, start=1):
            file.write(f"{number}. {quote['text']}\n")
            file.write(f"   Author: {quote['author']}\n")
            file.write(f"   Tags: {', '.join(quote['tags']) or 'None'}\n")
            file.write("-" * 75 + "\n")


def print_summary(quotes):
    """Display total quotes, most quoted author, and most common tag."""
    print("\n" + "=" * 55)
    print("SCRAPING SUMMARY")
    print("=" * 55)
    print(f"Total quotes collected: {len(quotes)}")

    if not quotes:
        print("No data was collected. Check your internet connection and try again.")
        return

    author_counts = Counter(quote["author"] for quote in quotes)
    tag_counts = Counter(
        tag for quote in quotes for tag in quote["tags"]
    )

    most_common_author, author_count = author_counts.most_common(1)[0]
    print(f"Most quoted author: {most_common_author} ({author_count} quote(s))")

    if tag_counts:
        most_common_tag, tag_count = tag_counts.most_common(1)[0]
        print(f"Most common tag: {most_common_tag} ({tag_count} occurrence(s))")
    else:
        print("Most common tag: No tags found")

    print("=" * 55)


def main():
    print("=" * 55)
    print("INTERN CIRCLE - PROJECT 04")
    print("WEB SCRAPER FOR QUOTES")
    print("=" * 55)
    print(f"Source: {BASE_URL}")
    print("Please wait while the scraper collects the quotes...\n")

    quotes = scrape_quotes()

    if quotes:
        save_json(quotes)
        save_text(quotes)
        print("\nFiles saved successfully:")
        print("  - quotes.json")
        print("  - quotes.txt")

    print_summary(quotes)


if __name__ == "__main__":
    main()
