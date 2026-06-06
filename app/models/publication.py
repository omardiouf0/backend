from datetime import date
from typing import Optional
from sqlalchemy import CheckConstraint, Date, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.enums import DataClassification, PublicationType, ValidationStatus


class Publication(Base):
    __tablename__ = "publication"
    __table_args__ = (
        CheckConstraint("annee >= 1900 AND annee <= 2100", name="ck_publication_annee"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    titre: Mapped[str] = mapped_column(String(500), nullable=False)
    resume: Mapped[str | None] = mapped_column(Text, nullable=True)
    type: Mapped[Optional[PublicationType]] = mapped_column(String(50), nullable=True)
    annee: Mapped[int | None] = mapped_column(Integer, nullable=True)
    doi: Mapped[str | None] = mapped_column(String(255), unique=True, nullable=True)
    fichier_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    date_publication: Mapped[date | None] = mapped_column(Date, nullable=True)
    
    # Classification des données
    classification: Mapped[DataClassification] = mapped_column(
        String(20),
        nullable=False,
        default=DataClassification.PUBLIC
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
    axe_id: Mapped[int] = mapped_column(ForeignKey("axe.id", ondelete="RESTRICT"))
    projet_id: Mapped[int | None] = mapped_column(ForeignKey("projet.id", ondelete="SET NULL"))
    
    # Relations ORM
    axe: Mapped["Axe"] = relationship("Axe", back_populates="publications")
    projet: Mapped[Optional["Projet"]] = relationship("Projet", back_populates="publications")
    validateur: Mapped[Optional["User"]] = relationship("User")
