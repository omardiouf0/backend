from datetime import datetime

from sqlalchemy import ForeignKey, String, Text, TIMESTAMP, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Simulation(Base):
    __tablename__ = "simulation"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    type: Mapped[str | None] = mapped_column(String(100), nullable=True)
    parametres: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    resultats: Mapped[str | None] = mapped_column(Text, nullable=True)
    date_execution: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        nullable=False,
        server_default=func.now(),
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    # Relations ORM
    user: Mapped["User"] = relationship("User")
