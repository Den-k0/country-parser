import sys

from src.scraper.repository import CountryRepository
from src.scraper.wiki_scraper import WikiCountryScraper


class CountryService:
    """Service to work with the scraper and repository."""

    def __init__(self, scraper: WikiCountryScraper, repo: CountryRepository):
        """Initialize the service with a scraper and repository."""
        self.scraper = scraper
        self.repo = repo

    def update_countries(self):
        """Fetch countries data via the scraper and save it to the database."""
        data = self.scraper.fetch_data()
        self.repo.save_all(data)
        print(f"Saved {len(data)} countries to DB")

    def print_stats(self):
        """Print statistics by region and population of countries."""
        countries = self.repo.get_all()
        regions: dict[str, list] = {}

        for country in countries:
            regions.setdefault(country.region, []).append(country)

        for region, region_countries in regions.items():
            total_population = sum(c.population or 0 for c in region_countries)
            biggest_country = max(region_countries)
            smallest_country = min(region_countries)

            print("==============================")
            print(f"Region: {region}")
            print(f"Total population: {total_population}")
            print(f"Largest country: {biggest_country.name}")
            print(f"Population: {biggest_country.population}")
            print(f"Smallest country: {smallest_country.name}")
            print(f"Population: {smallest_country.population}")


if __name__ == "__main__":
    scraper = WikiCountryScraper()
    repo = CountryRepository()
    service = CountryService(scraper, repo)

    command = sys.argv[1] if len(sys.argv) > 1 else "all"

    if command == "fetch":
        service.update_countries()
    elif command == "print":
        service.print_stats()
    else:
        service.update_countries()
        service.print_stats()
