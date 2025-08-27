from abc import ABC, abstractmethod
from typing import Any


class Scraper(ABC):
    """Abstract base class for all scrapers."""

    @abstractmethod
    def fetch_data(self) -> list[dict[str, Any]]:
        """Return a list of dictionaries containing scraped data."""
