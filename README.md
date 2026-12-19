# Web Scraper for Headlines

## Project Overview
A Python-based web scraping application that collects news headlines from multiple news websites using Requests and BeautifulSoup.

The application extracts headline titles, URLs, and publication times (if available), and stores the collected data in JSON and CSV formats.

## Features
- Scrapes headlines from multiple news sources (BBC News and The Guardian).
- Extracts headline titles, URLs, and publication timestamps.
- Filters headlines using user-defined keywords.
- Exports scraped data into JSON and CSV formats.
- Checks website permissions through robots.txt.
- Implements request delays to avoid excessive requests.
- Handles network errors and exceptions.
- Maintains activity logs using Python Logging.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- JSON
- CSV
- Logging

## Project Structure

```text
Web-Scraper-for-Headlines/
│
├── main.py
├── README.md
├── .gitignore
├── headlines.json
├── headlines.csv
└── scraper.log
```

## Installation

1. Clone this repository:

```bash
git clone https://github.com/Deepikadadwal11/Web-Scrapper-For-Headlines.git
```

2. Navigate to the project directory.

3. Install the required libraries:

```bash
pip install requests beautifulsoup4
```

## How to Run

Execute the following command:

```bash
python main.py
```

Enter a keyword to filter headlines or press Enter to display all available headlines.

## Output Files

- **headlines.json:** Stores extracted headlines in JSON format.
- **headlines.csv:** Stores extracted headlines in CSV format.
- **scraper.log:** Records scraping activities and errors.

## Error Handling and Responsible Scraping

- Checks robots.txt permissions before scraping.
- Uses request timeouts and delays.
- Handles network and HTTP request errors.
- Logs scraping activities and failures.

## Learning Outcomes

This project demonstrates practical implementation of:

- Web scraping and HTML parsing.
- HTTP requests and response handling.
- Data extraction and filtering.
- JSON and CSV file handling.
- Exception handling and logging.
- Responsible web scraping practices.

## Disclaimer

This project was developed for educational purposes as a Python internship task. Scraping availability depends on website policies, robots.txt permissions, access restrictions, and HTML structure. No attempt is made to bypass website restrictions.