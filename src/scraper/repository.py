from sqlalchemy import select

from src.db import postgres_db
from src.models import Country


class CountryRepository:

    def save_all(self, countries_data: list[dict]):
        with postgres_db.get_session() as db:
            db.query(Country).delete()
            db.bulk_save_objects([Country(**data) for data in countries_data])
            db.commit()

    def get_all(self) -> list[Country]:
        with postgres_db.get_session() as db:
            return db.execute(select(Country)).scalars().all()
