from datetime import date
from sqlalchemy import ForeignKey, Date
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class ResponsableAxe(Base):
    __tablename__ = "responsable_axe"

    chercheur_id: Mapped[int] = mapped_column(
        ForeignKey("chercheur.id", ondelete="CASCADE"),
        primary_key=True,
    )
    axe_id: Mapped[int] = mapped_column(
        ForeignKey("axe.id", ondelete="RESTRICT"),
        nullable=False,
        unique=True,
    )
    date_debut: Mapped[date | None] = mapped_column(Date, nullable=True)
    date_fin: Mapped[date | None] = mapped_column(Date, nullable=True)
