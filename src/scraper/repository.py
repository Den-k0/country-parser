from sqlalchemy import select

from src.db import get_postgresql_db
from src.models import Country


class CountryRepository:

    def save_all(self, countries_data: list[dict]):
        with get_postgresql_db() as db:
            db.query(Country).delete()
            db.bulk_save_objects([Country(**data) for data in countries_data])
            db.commit()

    def get_all(self) -> list[Country]:
        with get_postgresql_db() as db:
            return db.execute(select(Country)).scalars().all()
