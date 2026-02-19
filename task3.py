"""
Task 3: Web Scraper for News Headlines
Objective: Scrape top news headlines and save them to a .txt file
Tools Used: requests, BeautifulSoup
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_headlines():
    # Target news website (can be changed if needed)
    url = "https://www.bbc.com/news"

    # Adding User-Agent to avoid request blocking
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    try:
        print("Connecting to news website...")
        response = requests.get(url, headers=headers, timeout=10)

        # Check HTTP status
        if response.status_code != 200:
            print(f"Failed to fetch page. Status code: {response.status_code}")
            return

        # Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Find headline tags (BBC mainly uses h3 for headlines)
        headlines = soup.find_all("h3")

        if not headlines:
            print("No headlines found.")
            return

        # Create output file
        filename = "news_headlines.txt"
        with open(filename, "w", encoding="utf-8") as file:
            file.write("Top News Headlines\n")
            file.write(f"Scraped on: {datetime.now()}\n")
            file.write("-" * 50 + "\n\n")

            count = 0
            for headline in headlines:
                title = headline.get_text(strip=True)
                if title:
                    count += 1
                    file.write(f"{count}. {title}\n")

        print(f"Successfully scraped {count} headlines.")
        print(f"Saved to file: {filename}")

    except requests.exceptions.RequestException as e:
        print("Network error occurred:", e)
    except Exception as e:
        print("An unexpected error occurred:", e)


# Program execution starts here
if __name__ == "__main__":
    scrape_headlines()