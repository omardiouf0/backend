from sqlalchemy import Boolean, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class Rediger(Base):
    __tablename__ = "rediger"

    chercheur_id: Mapped[int] = mapped_column(
        ForeignKey("chercheur.id"),
        primary_key=True
    )
    publication_id: Mapped[int] = mapped_column(
        ForeignKey("publication.id"),
        primary_key=True
    )
    est_auteur_principal: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    ordre_auteur: Mapped[int | None] = mapped_column(Integer, nullable=True)
