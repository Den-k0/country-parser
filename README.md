# Country Parser

## Description
A simple country scraper that fetches data from Wikipedia, saves it to PostgreSQL, and outputs aggregated statistics by region.

## Technologies
- **Python 3.12** – main programming language
- **SQLAlchemy** – ORM for PostgreSQL
- **PostgreSQL 17** – relational database
- **Alembic** – database migrations
- **Docker & Docker Compose** – containerization and service orchestration
- **Poetry** – dependency management
- **Requests** – HTTP library for fetching Wikipedia pages
- **BeautifulSoup4** – parsing HTML content

## Project structure
```
src/
 ├─ config.py        # Configurations (DB, URL for scraping)
 ├─ db.py            # Connection to PostgreSQL
 ├─ models.py        # SQLAlchemy models
 └─ scraper/
     ├─ base.py          # Base class Scraper
     ├─ wiki_scraper.py  # Scraper for Wikipedia
     ├─ repository.py    # DB operations
     └─ main.py          # Main script to run
```

## Setup
1. Clone the repository:
```bash
git clone https://github.com/Den-k0/country-parser.git
cd country-parser
```
2. Change name of `.env.sample` to `.env`.

## Run
Make sure that Docker is installed and running on your machine.
1. Run get_data (parsing and saving data to DB):
```bash
docker-compose up get_data
```
2. Display aggregated data by region:
```bash
docker-compose up print_data
```

## Additional info
After running docker don't forget to stop and remove containers:
```bash
docker-compose down
```
