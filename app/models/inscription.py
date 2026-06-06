from datetime import datetime

from sqlalchemy import ForeignKey, String, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Inscription(Base):
    __tablename__ = "inscription"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.id", ondelete="CASCADE"),
        primary_key=True,
    )
    evenement_id: Mapped[int] = mapped_column(
        ForeignKey("evenement.id", ondelete="CASCADE"),
        primary_key=True,
    )
    date_inscription: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        nullable=False,
        server_default=func.now(),
    )
    statut: Mapped[str | None] = mapped_column(String(50), default="confirmee", nullable=True)
    
    # Relations ORM
    user: Mapped["User"] = relationship("User")
    evenement: Mapped["Evenement"] = relationship("Evenement")
