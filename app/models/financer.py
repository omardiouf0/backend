from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class Financer(Base):
    __tablename__ = "financer"

    bailleur_id: Mapped[int] = mapped_column(
        ForeignKey("bailleur.id", ondelete="CASCADE"),
        primary_key=True,
    )
    projet_id: Mapped[int] = mapped_column(
        ForeignKey("projet.id", ondelete="CASCADE"),
        primary_key=True,
    )
    montant: Mapped[Decimal | None] = mapped_column(Numeric(15, 2), nullable=True)
    devise: Mapped[str | None] = mapped_column(String(10), default="EUR", nullable=True)
