# InternCircle Project 04 – Web Scraper for Headlines & Quotes

## Project overview
This Python project collects quotes from **Quotes to Scrape**, a public website created for practising web scraping.

For each quote, the scraper collects:
- Quote text
- Author
- Tags

It follows the website's **Next** link to visit additional pages and saves the collected data in JSON and readable text formats.

## Files
- `scraper.py` – Main web-scraping program.
- `requirements.txt` – Required third-party Python libraries.
- `quotes.json` – Created automatically when the scraper runs.
- `quotes.txt` – Created automatically when the scraper runs.

## Requirements
- Python 3.10 or newer
- Internet connection
- `requests`
- `beautifulsoup4`

## Setup and run

### 1. Open the project folder
Open this folder in VS Code.

### 2. (Recommended) Create a virtual environment
In the VS Code terminal, run:

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

### 3. Install the libraries
```bash
pip install -r requirements.txt
```

Or install directly:
```bash
pip install requests beautifulsoup4
```

### 4. Run the scraper
```bash
python scraper.py
```

When it finishes, `quotes.json` and `quotes.txt` will appear in the same folder. The terminal will also show the total number of quotes, the most quoted author, and the most common tag.

## How it works
1. `requests` downloads the page HTML.
2. `raise_for_status()` detects unsuccessful HTTP responses.
3. BeautifulSoup parses the HTML.
4. CSS selectors locate each `div.quote`, its `span.text`, `small.author`, and `a.tag` elements.
5. The scraper follows the Next link until there are no more pages or the safety page limit is reached.
6. `time.sleep(1)` pauses between page requests.
7. The `json` module and normal file handling save the results.

## Responsible scraping rules
- This exercise uses `https://quotes.toscrape.com/`, a site provided for scraping practice.
- The scraper uses a descriptive User-Agent and a 10-second timeout.
- It waits one second between page requests and has a maximum page limit.
- It does not access login-protected pages or collect personal data.
- For any other website, check its terms of service and `robots.txt` first, and scrape only what is permitted.

## Troubleshooting
- If you see a network or timeout message, check your internet connection and run the program again later.
- If Python cannot find a library, activate your virtual environment and run `pip install -r requirements.txt`.
- Website HTML can change. If the page structure changes, review the CSS selectors in `extract_quotes()`.

## Learning outcomes
This project practises HTTP requests, HTML parsing, CSS selectors, pagination, exception handling, JSON output, text-file output, and responsible web scraping.
