from datetime import date
from typing import Optional
from sqlalchemy import CheckConstraint, Date, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.enums import DataClassification, ProjetStatut, ValidationStatus


class Projet(Base):
    __tablename__ = "projet"
    __table_args__ = (
        CheckConstraint(
            "statut IN ('en_cours', 'termine', 'suspendu', 'planifie')",
            name="ck_projet_statut",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    titre: Mapped[str] = mapped_column(String(500), nullable=False)
    thematique: Mapped[str | None] = mapped_column(String(255), nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    date_debut: Mapped[date | None] = mapped_column(Date, nullable=True)
    date_fin: Mapped[date | None] = mapped_column(Date, nullable=True)
    budget: Mapped[float | None] = mapped_column(Float, nullable=True)
    statut: Mapped[Optional[ProjetStatut]] = mapped_column(String(50), nullable=True)
    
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
    responsable_id: Mapped[int] = mapped_column(ForeignKey("chercheur.id", ondelete="RESTRICT"))
    
    # Relations ORM
    axe: Mapped["Axe"] = relationship("Axe", back_populates="projets")
    responsable: Mapped["Chercheur"] = relationship(
        "Chercheur",
        back_populates="projets_responsable"
    )
    validateur: Mapped[Optional["User"]] = relationship("User")
    
    # Publications associées
    publications: Mapped[list["Publication"]] = relationship(
        "Publication",
        back_populates="projet"
    )
    
    # Datasets associés
    datasets: Mapped[list["Dataset"]] = relationship(
        "Dataset",
        back_populates="projet"
    )
