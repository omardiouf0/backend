from typing import Optional
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Directeur(Base):
    __tablename__ = "directeur"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nom_complet: Mapped[str] = mapped_column(String(255), nullable=False)
    titre: Mapped[str | None] = mapped_column(String(100), nullable=True)
    photo: Mapped[str | None] = mapped_column(String(255), nullable=True)
    institution: Mapped[str | None] = mapped_column(String(255), nullable=True)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    telephone: Mapped[str | None] = mapped_column(String(50), nullable=True)
    scope: Mapped[str | None] = mapped_column(String(50), nullable=True)
    
    # Relation avec User (optionnelle)
    user_id: Mapped[int | None] = mapped_column(ForeignKey("user.id", ondelete="SET NULL"))
    
    # Relations ORM
    user: Mapped[Optional["User"]] = relationship("User")
