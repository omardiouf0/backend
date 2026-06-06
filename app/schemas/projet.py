from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict

from app.models.enums import DataClassification, ProjetStatut, ValidationStatus


class ProjetBase(BaseModel):
    """Base schema without workflow fields."""
    titre: str
    thematique: str | None = None
    description: str | None = None
    date_debut: date | None = None
    date_fin: date | None = None
    budget: Decimal | None = None
    statut: ProjetStatut | None = None
    classification: DataClassification = DataClassification.PUBLIC


class ProjetCreate(ProjetBase):
    """Schema for creating a projet.
    
    Note: statut_validation, validateur_id, date_validation, and commentaire_validation
    are automatically set by the workflow based on the user's role.
    """
    axe_id: int
    responsable_id: int


class ProjetUpdate(BaseModel):
    titre: str | None = None
    thematique: str | None = None
    description: str | None = None
    date_debut: date | None = None
    date_fin: date | None = None
    budget: Decimal | None = None
    statut: ProjetStatut | None = None
    classification: DataClassification | None = None
    statut_validation: ValidationStatus | None = None
    axe_id: int | None = None
    responsable_id: int | None = None
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None


class ProjetResponse(ProjetBase):
    id: int
    axe_id: int
    responsable_id: int
    statut_validation: ValidationStatus
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None
    
    model_config = ConfigDict(from_attributes=True)
