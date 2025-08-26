import os

from dotenv import load_dotenv

load_dotenv()

WIKI_URL = "https://en.wikipedia.org/w/index.php?title=List_of_countries_by_population_(United_Nations)&oldid=1215058959"

POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_HOST = os.getenv("POSTGRES_HOST")
POSTGRES_DB_PORT = int(os.getenv("POSTGRES_DB_PORT"))
POSTGRES_DB = os.getenv("POSTGRES_DB")

POSTGRESQL_DATABASE_URL = (
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@"
    f"{POSTGRES_HOST}:{POSTGRES_DB_PORT}/{POSTGRES_DB}"
)
