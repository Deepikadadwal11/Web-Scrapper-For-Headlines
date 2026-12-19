import csv
import logging
import requests
from bs4 import BeautifulSoup
import json
import time
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

logging.basicConfig(
    filename="scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
# News website
NEWS_SOURCES = {
    "BBC": "https://www.bbc.com/news",
    "Guardian": "https://www.theguardian.com/international"
}
HEADERS = {
    "User-Agent": "StudentHeadlineScraper/1.0 (educational project)"
}


def check_robots_permission(url):
    """Check whether scraping is allowed by robots.txt."""
    robots_url = urljoin(url, "/robots.txt")

    parser = RobotFileParser()
    parser.set_url(robots_url)
    parser.read()

    return parser.can_fetch(HEADERS["User-Agent"], url)



def scrape_headlines():
    headlines = []

    for source, base_url in NEWS_SOURCES.items():
        try:
            print(f"\nConnecting to {source}...")
            logging.info(f"Connecting to {source}")

            if not check_robots_permission(base_url):
                print(f"Scraping not allowed for {source}.")
                continue

            response = requests.get(
                base_url,
                headers=HEADERS,
                timeout=15
            )
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            articles = soup.select("h2")

            for article in articles:
                link = article.find_parent("a")
                title = article.get_text(" ", strip=True)

                if not title or not link:
                    continue

                url = urljoin(base_url, link.get("href", ""))

                if not url.startswith("https://"):
                    continue

                time_tag = article.find_next("time")

                published_time = (
                    time_tag.get("datetime") or time_tag.get_text(strip=True)
                    if time_tag else "Not available"
                )

                headlines.append({
                    "source": source,
                    "title": title,
                    "url": url,
                    "time": published_time
                })

            print(f"{source} completed.")
            logging.info(f"{source} scraping completed")

            time.sleep(3)

        except requests.exceptions.RequestException as error:
            print(f"{source} error:", error)
            logging.error(f"{source} scraping failed: {error}")

    return headlines


def save_to_json(headlines):
    with open("headlines.json", "w", encoding="utf-8") as file:
        json.dump(headlines, file, indent=4, ensure_ascii=False)

    print("\nHeadlines saved to headlines.json")


def filter_headlines(headlines):
    keyword = input("\nEnter keyword to filter (or press Enter to skip): ").strip().lower()

    if not keyword:
        return headlines

    filtered = [
        item for item in headlines
        if keyword in item["title"].lower()
    ]

    return filtered


def save_to_csv(headlines):
    with open("headlines.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = ["source","title", "url", "time"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(headlines)

    print("Headlines saved to headlines.csv")

# Run program
news = scrape_headlines()

news = filter_headlines(news)

for item in news:
    print("\nTitle:", item["title"])
    print("URL:", item["url"])
    print("Time:", item["time"])

save_to_json(news)
save_to_csv(news)

print("\nTotal headlines:", len(news))

import os

print("\nChecking CSV file...")

print("Current folder:", os.getcwd())

save_to_csv(news)

print("CSV file location:", os.path.abspath("headlines.csv"))

print("CSV exists:", os.path.exists("headlines.csv"))

