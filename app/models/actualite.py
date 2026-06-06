"""Actualité model pour les news/actualités du portail UMMISCO."""
from datetime import date
from typing import Optional
from sqlalchemy import String, Text, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.enums import ValidationStatus, DataClassification


class Actualite(Base):
    """
    Model pour les actualités du laboratoire.
    
    Chaque actualité représente une nouvelle, un événement important,
    une annonce, ou une mise à jour à afficher sur le portail.
    """
    __tablename__ = "actualite"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    
    # Champs principaux (Français - langue par défaut)
    titre: Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    contenu: Mapped[str] = mapped_column(Text, nullable=False)
    
    # Champs de traduction (Anglais)
    titre_en: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    contenu_en: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Multimedia
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Métadonnées
    auteur_id: Mapped[Optional[int]] = mapped_column(ForeignKey("user.id"), nullable=True)
    date_publication: Mapped[date] = mapped_column(Date, nullable=False, default=date.today)
    date_creation: Mapped[date] = mapped_column(Date, nullable=False, default=date.today)
    date_mise_a_jour: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    # Workflow de validation (comme publications, projets, etc.)
    statut_validation: Mapped[ValidationStatus] = mapped_column(
        default=ValidationStatus.PENDING
    )
    validateur_id: Mapped[Optional[int]] = mapped_column(ForeignKey("user.id"), nullable=True)
    date_validation: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    commentaire_validation: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Classification des données
    classification: Mapped[DataClassification] = mapped_column(
        default=DataClassification.PUBLIC
    )
    
    # Relations
    auteur: Mapped[Optional["User"]] = relationship(
        "User",
        foreign_keys=[auteur_id],
        back_populates="actualites"
    )
    validateur: Mapped[Optional["User"]] = relationship(
        "User",
        foreign_keys=[validateur_id],
        back_populates="actualites_validees"
    )
