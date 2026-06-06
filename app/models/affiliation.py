from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class Affiliation(Base):
    __tablename__ = "affiliation"

    chercheur_id: Mapped[int] = mapped_column(
        ForeignKey("chercheur.id", ondelete="CASCADE"),
        primary_key=True
    )
    axe_id: Mapped[int] = mapped_column(
        ForeignKey("axe.id", ondelete="CASCADE"),
        primary_key=True
    )
