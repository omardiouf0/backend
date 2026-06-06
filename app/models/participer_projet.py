from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class ParticiperProjet(Base):
    __tablename__ = "participer_projet"

    chercheur_id: Mapped[int] = mapped_column(
        ForeignKey("chercheur.id", ondelete="CASCADE"),
        primary_key=True,
    )
    projet_id: Mapped[int] = mapped_column(
        ForeignKey("projet.id", ondelete="CASCADE"),
        primary_key=True,
    )
    role_projet: Mapped[str | None] = mapped_column(String(100), nullable=True)
