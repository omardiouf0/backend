from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class Supervision(Base):
    __tablename__ = "supervision"

    chercheur_id: Mapped[int] = mapped_column(
        ForeignKey("chercheur.id", ondelete="CASCADE"),
        primary_key=True,
    )
    doctorant_id: Mapped[int] = mapped_column(
        ForeignKey("chercheur.id", ondelete="CASCADE"),
        primary_key=True,
    )
