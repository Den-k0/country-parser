from dataclasses import dataclass

import requests
from bs4 import BeautifulSoup

URL = "https://en.wikipedia.org/w/index.php?title=List_of_countries_by_population_(United_Nations)&oldid=1215058959"


@dataclass
class Country:
    name: str
    region: str
    population: int | None


def parse_int(text: str):
    return int(text.replace(",", "")) if text != "N/A" else None


def parse_single_row(row):
    cols = row.select("td")

    return Country(
        name=cols[0].select_one("a").text,
        population=parse_int(cols[2].text),
        region=cols[4].text
    )


def get_data():
    text = requests.get(URL).content
    soup = BeautifulSoup(text, "html.parser")
    wikitable = soup.select("table.wikitable tbody tr")
    return [parse_single_row(country) for country in wikitable[2:]]


def print_data():
    for country in get_data():
        print(country)


if __name__ == "__main__":
    print_data()
