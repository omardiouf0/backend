from datetime import date
from pydantic import BaseModel, ConfigDict

from app.models.enums import DataClassification, ValidationStatus


class DatasetBase(BaseModel):
    """Base schema without workflow fields."""
    nom: str
    description: str | None = None
    licence: str | None = None
    url_acces: str | None = None
    format: str | None = None
    taille: str | None = None  # Ex: "150 Mo"
    version: str | None = None
    date_publication: date | None = None
    classification: DataClassification = DataClassification.PROTEGE


class DatasetCreate(DatasetBase):
    """Schema for creating a dataset.
    
    Note: statut_validation, validateur_id, date_validation, and commentaire_validation
    are automatically set by the workflow based on the user's role.
    """
    chercheur_id: int | None = None
    axe_id: int | None = None
    projet_id: int | None = None


class DatasetUpdate(BaseModel):
    nom: str | None = None
    description: str | None = None
    licence: str | None = None
    url_acces: str | None = None
    format: str | None = None
    taille: str | None = None
    version: str | None = None
    date_publication: date | None = None
    classification: DataClassification | None = None
    statut_validation: ValidationStatus | None = None
    chercheur_id: int | None = None
    axe_id: int | None = None
    projet_id: int | None = None
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None


class DatasetResponse(DatasetBase):
    id: int
    chercheur_id: int | None = None
    axe_id: int | None = None
    projet_id: int | None = None
    statut_validation: ValidationStatus
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None
    
    model_config = ConfigDict(from_attributes=True)
