from contextlib import contextmanager

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base

from src.config import config

Base = declarative_base()


class PostgresDB:
    """Class to work with PostgreSQL via SQLAlchemy."""
    def __init__(self, database_url: str):
        self.engine = create_engine(database_url)
        self.PostgresqlSessionLocal = sessionmaker(
            autocommit=False, autoflush=False, bind=self.engine
        )

    @contextmanager
    def get_session(self) -> Session:
        """Context manager to create and close a database session."""
        db = self.PostgresqlSessionLocal()
        try:
            yield db
        finally:
            db.close()


postgres_db = PostgresDB(config.POSTGRESQL_DATABASE_URL)
