import requests
from bs4 import BeautifulSoup
from sqlalchemy import select

from src.config import WIKI_URL
from src.db import get_postgresql_db
from src.models import Country


def parse_int(text: str) -> int | None:
    return int(text.replace(",", "")) if text != "N/A" else None


def parse_single_row(row) -> dict:
    cols = row.select("td")

    return {
        "name": cols[0].select_one("a").text,
        "population": parse_int(cols[2].text),
        "region": cols[4].text
    }


def get_countries() -> list[dict]:
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/139.0.0.0 Safari/537.36"
    }
    response = requests.get(WIKI_URL, headers=headers).content
    soup = BeautifulSoup(response, "html.parser")
    wikitable = soup.select("table.wikitable tbody tr")

    return [parse_single_row(country) for country in wikitable[2:]]


def save_countries():
    countries_data = get_countries()

    with get_postgresql_db() as db:
        db.query(Country).delete()
        db.bulk_save_objects([Country(**data) for data in countries_data])
        db.commit()

    print(f"Saved {len(countries_data)} countries to the DB")


def print_data():
    with get_postgresql_db() as db:
        countries = db.execute(select(Country)).scalars().all()

    regions: dict[str, list[Country]] = {}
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
    print_data()
