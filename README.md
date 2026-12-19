# Web Scraper for Headlines

## Project Overview
A Python-based web scraping application that collects news headlines from multiple news websites using Requests and BeautifulSoup.

The application extracts headline titles, URLs and publication times (where available), and stores the collected data in JSON and CSV formats.

## Features
- Scrapes headlines from BBC News and The Guardian.
- Extracts title, URL and publication time.
- Filters headlines using user-defined keywords.
- Exports results to JSON and CSV files.
- Checks website robots.txt permissions.
- Implements request delays.
- Handles network errors and failed requests.
- Maintains activity logs using Python Logging.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- JSON
- CSV
- Logging

## Installation

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

## How to Run

1. Clone or download this repository.
2. Install the required libraries.
3. Run the application:

```bash
python main.py
```

4. Enter a keyword to filter headlines or press Enter to view all results.

## Output Files
- `headlines.json` – Stores scraped headlines in JSON format.
- `headlines.csv` – Stores scraped headlines in CSV format.
- `scraper.log` – Records scraping activity and errors.

## Project Purpose
Developed as a Python internship task to practice web scraping, HTML parsing, data extraction, file handling, error handling and logging.

## Note
Scraping availability depends on each website's robots.txt rules, access policies and HTML structure. Publication times may not be available for every headline.