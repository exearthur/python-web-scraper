import requests
from bs4 import BeautifulSoup
import csv


class QuoteScraper:
    def __init__(self):
        self.url = "https://quotes.toscrape.com/page/{}/"
        self.all_quotes = []
        self.all_authors = []

    def fetch_page(self, page):
        response = requests.get(self.url.format(page))
        return BeautifulSoup(response.text, 'html.parser')

    def parse_quotes(self, soup):
        quotes = soup.find_all("span", class_="text")
        authors = soup.find_all("small", class_="author")
        return quotes, authors

    def scrape_all_pages(self):
        page = 1
        while True:
            soup = self.fetch_page(page)
            quotes, authors = self.parse_quotes(soup)

            if not quotes:
                print("No more quotes found.")
                break

            self.all_quotes.extend(quotes)
            self.all_authors.extend(authors)

            next_button = soup.find("li", class_="next")
            if not next_button:
                print("No more pages to scrape.")
                break

            page += 1

    def save_to_csv(self):
        with open("C:/Users/darkv/Documents/dev/Python Web Scraper/quotes.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Quote", "Author"])
            for quote, author in zip(self.all_quotes, self.all_authors):
                writer.writerow([quote.text, author.text])


def main():
    scraper = QuoteScraper()
    scraper.scrape_all_pages()
    scraper.save_to_csv()


if __name__ == "__main__":
    main()
