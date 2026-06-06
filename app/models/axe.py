from datetime import date
from sqlalchemy import Date, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Axe(Base):
    __tablename__ = "axe"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nom: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    thematique: Mapped[str | None] = mapped_column(String(255), nullable=True)
    date_creation: Mapped[date | None] = mapped_column(Date, nullable=True)
    
    # Relations ORM
    chercheurs: Mapped[list["Chercheur"]] = relationship(
        "Chercheur",
        back_populates="axe"
    )
    
    # Projets associés à cet axe
    projets: Mapped[list["Projet"]] = relationship(
        "Projet",
        back_populates="axe"
    )
    
    # Publications associées à cet axe
    publications: Mapped[list["Publication"]] = relationship(
        "Publication",
        back_populates="axe"
    )
    
    # Datasets associés à cet axe
    datasets: Mapped[list["Dataset"]] = relationship(
        "Dataset",
        back_populates="axe"
    )
    
    # Événements associés à cet axe
    evenements: Mapped[list["Evenement"]] = relationship(
        "Evenement",
        back_populates="axe"
    )
