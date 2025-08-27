import requests
from bs4 import BeautifulSoup

from src.config import config
from src.scraper.base import Scraper


class WikiCountryScraper(Scraper):
    """Scraper for countries from a Wikipedia table."""

    def __init__(self, url: str = config.WIKI_URL):
        """Initialize the scraper with URL and request headers."""
        self.url = url
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/139.0.0.0 Safari/537.36"
        }

    def _parse_int(self, text: str) -> int | None:
        """Parse a string to int or return None if 'N/A'."""
        return int(text.replace(",", "")) if text != "N/A" else None

    def _parse_row(self, row) -> dict:
        """Parse an HTML table row and return a dictionary representing a country."""
        cols = row.select("td")
        return {
            "name": cols[0].select_one("a").text,
            "population": self._parse_int(cols[2].text),
            "region": cols[4].text
        }

    def fetch_data(self) -> list[dict]:
        """Fetch the Wikipedia table HTML and return a list of countries."""
        response = requests.get(self.url, headers=self.headers).content
        soup = BeautifulSoup(response, "html.parser")
        wikitable = soup.select("table.wikitable tbody tr")
        return [self._parse_row(country) for country in wikitable[2:]]
