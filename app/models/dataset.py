from datetime import date
from typing import Optional
from sqlalchemy import Boolean, Date, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.enums import DataClassification, ValidationStatus


class Dataset(Base):
    __tablename__ = "dataset"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nom: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    licence: Mapped[str | None] = mapped_column(String(100), nullable=True)
    url_acces: Mapped[str | None] = mapped_column(String(500), nullable=True)
    format: Mapped[str | None] = mapped_column(String(50), nullable=True)
    taille: Mapped[str | None] = mapped_column(String(50), nullable=True)  # Ex: "150 Mo"
    version: Mapped[str | None] = mapped_column(String(20), nullable=True)
    date_publication: Mapped[date | None] = mapped_column(Date, nullable=True)
    
    # Classification des données (par défaut PROTEGE pour les datasets)
    classification: Mapped[DataClassification] = mapped_column(
        String(20),
        nullable=False,
        default=DataClassification.PROTEGE
    )
    
    # Workflow de validation
    statut_validation: Mapped[ValidationStatus] = mapped_column(
        String(20),
        nullable=False,
        default=ValidationStatus.DRAFT
    )
    validateur_id: Mapped[int | None] = mapped_column(ForeignKey("user.id", ondelete="SET NULL"))
    date_validation: Mapped[date | None] = mapped_column(Date, nullable=True)
    commentaire_validation: Mapped[str | None] = mapped_column(Text, nullable=True)
    
    # Relations
    chercheur_id: Mapped[int | None] = mapped_column(ForeignKey("chercheur.id", ondelete="SET NULL"))
    axe_id: Mapped[int | None] = mapped_column(ForeignKey("axe.id", ondelete="SET NULL"))
    projet_id: Mapped[int | None] = mapped_column(ForeignKey("projet.id", ondelete="SET NULL"))
    
    # Relations ORM
    chercheur: Mapped[Optional["Chercheur"]] = relationship(
        "Chercheur",
        back_populates="datasets"
    )
    axe: Mapped[Optional["Axe"]] = relationship("Axe", back_populates="datasets")
    projet: Mapped[Optional["Projet"]] = relationship("Projet", back_populates="datasets")
    validateur: Mapped[Optional["User"]] = relationship("User")
    
    # Téléchargements
    telechargements: Mapped[list["Telechargement"]] = relationship(
        "Telechargement",
        back_populates="dataset"
    )
