from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.db import Base


class Country(Base):
    """Country model for the 'countries' table."""
    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    region: Mapped[str] = mapped_column(String(255), nullable=False)
    population: Mapped[int | None] = mapped_column(Integer, nullable=True)

    def __repr__(self) -> str:
        """Readable string representation of the Country object."""
        return (
            f"Country(id={self.id}, name={self.name},"
            f"region={self.region}, population={self.population})"
        )

    def __lt__(self, other: "Country") -> bool:
        """Compare two countries by population (for min, max functions)."""
        if self.population is None and other.population is None:
            return False
        if self.population is None:
            return False
        if other.population is None:
            return True
        return self.population < other.population

    def __gt__(self, other: "Country") -> bool:
        """Compare two countries by population (for min, max functions)."""
        if self.population is None and other.population is None:
            return False
        if self.population is None:
            return False
        if other.population is None:
            return True
        return self.population > other.population
