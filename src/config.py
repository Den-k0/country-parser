import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Project configuration: Wikipedia URL and PostgreSQL settings."""
    WIKI_URL: str = (
        "https://en.wikipedia.org/w/index.php?title="
        "List_of_countries_by_population_(United_Nations)&oldid=1215058959"
    )

    POSTGRES_USER: str = os.getenv("POSTGRES_USER")
    POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD")
    POSTGRES_HOST: str = os.getenv("POSTGRES_HOST")
    POSTGRES_DB_PORT: int = int(os.getenv("POSTGRES_DB_PORT", 5432))
    POSTGRES_DB: str = os.getenv("POSTGRES_DB")

    POSTGRESQL_DATABASE_URL: str = (
        f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@"
        f"{POSTGRES_HOST}:{POSTGRES_DB_PORT}/{POSTGRES_DB}"
    )


config = Config()
