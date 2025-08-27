from abc import ABC, abstractmethod
from typing import Any


class Scraper(ABC):

    @abstractmethod
    def fetch_data(self) -> list[dict[str, Any]]:
        pass
