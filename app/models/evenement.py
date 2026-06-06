from datetime import date, time
from typing import Optional
from sqlalchemy import Date, ForeignKey, String, Time, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base
from app.models.enums import DataClassification, EvenementType, ValidationStatus


class Evenement(Base):
    __tablename__ = "evenement"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    titre: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    date_debut: Mapped[date | None] = mapped_column(Date, nullable=True)
    date_fin: Mapped[date | None] = mapped_column(Date, nullable=True)
    heure_debut: Mapped[time | None] = mapped_column(Time, nullable=True)
    heure_fin: Mapped[time | None] = mapped_column(Time, nullable=True)
    lieu: Mapped[str | None] = mapped_column(String(255), nullable=True)
    organisateur: Mapped[str | None] = mapped_column(String(255), nullable=True)
    participants: Mapped[str | None] = mapped_column(String(100), nullable=True)
    image: Mapped[str | None] = mapped_column(String(500), nullable=True)
    site_web: Mapped[str | None] = mapped_column(String(500), nullable=True)
    
    # Classification et type
    type: Mapped[Optional[EvenementType]] = mapped_column(String(50), nullable=True)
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
    axe_id: Mapped[int | None] = mapped_column(ForeignKey("axe.id", ondelete="SET NULL"))
    
    # Relations ORM
    axe: Mapped[Optional["Axe"]] = relationship("Axe", back_populates="evenements")
    validateur: Mapped[Optional["User"]] = relationship("User")
