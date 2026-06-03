import requests
from bs4 import BeautifulSoup
import csv

URL = "https://quotes.toscrape.com/page/{}/"


def fetch_page(page):
    response = requests.get(URL.format(page))
    return BeautifulSoup(response.text, 'html.parser')


def parse_quotes(soup):
    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")
    return quotes, authors


def scrape_all_pages():
    page = 1
    while True:
        soup = fetch_page(page)
        quotes, authors = parse_quotes(soup)

        for quote, author in zip(quotes, authors):
            print(quote.text)
            print(f"- {author.text}")
            print("-" * 40)

        next_button = soup.find("li", class_="next")
        if not next_button:
            print("No more pages to scrape.")
            break

        page += 1


def save_to_csv(quotes, authors):
    with open("C:/Users/darkv/Documents/dev/Python Web Scraper/quotes.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Quote", "Author"])
        for quote, author in zip(quotes, authors):
            writer.writerow([quote.text, author.text])


def main():
    all_quotes = []
    all_authors = []
    page = 1

    while True:
        soup = fetch_page(page)
        quotes, authors = parse_quotes(soup)

        if not quotes:
            print("No more quotes found.")
            break

        all_quotes.extend(quotes)
        all_authors.extend(authors)

        next_button = soup.find("li", class_="next")
        if not next_button:
            print("No more pages to scrape.")
            break

        page += 1

    save_to_csv(all_quotes, all_authors)


if __name__ == "__main__":
    main()
