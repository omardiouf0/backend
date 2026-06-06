from typing import Optional
from sqlalchemy import Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Chercheur(Base):
    __tablename__ = "chercheur"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nom_complet: Mapped[str] = mapped_column(String(255), nullable=False)
    titre: Mapped[str | None] = mapped_column(String(100), nullable=True)
    photo: Mapped[str | None] = mapped_column(String(255), nullable=True)
    institution: Mapped[str | None] = mapped_column(String(255), nullable=True)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    telephone: Mapped[str | None] = mapped_column(String(50), nullable=True)
    specialite: Mapped[str | None] = mapped_column(String(255), nullable=True)
    date_naissance: Mapped[Date | None] = mapped_column(Date, nullable=True)
    
    # Relations
    user_id: Mapped[int | None] = mapped_column(ForeignKey("user.id", ondelete="SET NULL"))
    axe_id: Mapped[int | None] = mapped_column(ForeignKey("axe.id", ondelete="SET NULL"))
    
    # Relations ORM
    user: Mapped[Optional["User"]] = relationship("User", back_populates="chercheur")
    axe: Mapped[Optional["Axe"]] = relationship("Axe", back_populates="chercheurs")
    
    # Projets où ce chercheur est responsable
    projets_responsable: Mapped[list["Projet"]] = relationship("Projet", back_populates="responsable")
    
    # Datasets créés par ce chercheur
    datasets: Mapped[list["Dataset"]] = relationship("Dataset", back_populates="chercheur")
