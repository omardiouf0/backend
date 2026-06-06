from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base
from app.models.enums import BailleurType


class Bailleur(Base):
    __tablename__ = "bailleur"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nom: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[BailleurType | None] = mapped_column(String(50), nullable=True)
    pays: Mapped[str | None] = mapped_column(String(100), nullable=True)
    site_web: Mapped[str | None] = mapped_column(String(500), nullable=True)
    logo: Mapped[str | None] = mapped_column(String(500), nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
