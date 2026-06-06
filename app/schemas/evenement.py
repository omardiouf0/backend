from datetime import date, time
from pydantic import BaseModel, ConfigDict

from app.models.enums import DataClassification, EvenementType, ValidationStatus


class EvenementBase(BaseModel):
    """Base schema without workflow fields."""
    titre: str
    description: str | None = None
    date_debut: date | None = None
    date_fin: date | None = None
    heure_debut: time | None = None
    heure_fin: time | None = None
    lieu: str | None = None
    organisateur: str | None = None
    participants: str | None = None
    image: str | None = None
    site_web: str | None = None
    type: EvenementType | None = None
    classification: DataClassification = DataClassification.PUBLIC


class EvenementCreate(EvenementBase):
    """Schema for creating an evenement.
    
    Note: statut_validation, validateur_id, date_validation, and commentaire_validation
    are automatically set by the workflow based on the user's role.
    """
    axe_id: int | None = None


class EvenementUpdate(BaseModel):
    titre: str | None = None
    description: str | None = None
    date_debut: date | None = None
    date_fin: date | None = None
    heure_debut: time | None = None
    heure_fin: time | None = None
    lieu: str | None = None
    organisateur: str | None = None
    participants: str | None = None
    image: str | None = None
    site_web: str | None = None
    type: EvenementType | None = None
    classification: DataClassification | None = None
    statut_validation: ValidationStatus | None = None
    axe_id: int | None = None
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None


class EvenementResponse(EvenementBase):
    id: int
    axe_id: int | None = None
    statut_validation: ValidationStatus
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None
    
    model_config = ConfigDict(from_attributes=True)
