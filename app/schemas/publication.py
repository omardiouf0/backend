from datetime import date
from pydantic import BaseModel, ConfigDict

from app.models.enums import DataClassification, PublicationType, ValidationStatus


class PublicationBase(BaseModel):
    """Base schema without workflow fields."""
    titre: str
    resume: str | None = None
    type: PublicationType | None = None
    annee: int | None = None
    doi: str | None = None
    fichier_url: str | None = None
    date_publication: date | None = None
    classification: DataClassification = DataClassification.PUBLIC


class PublicationCreate(PublicationBase):
    """Schema for creating a publication.
    
    Note: statut_validation, validateur_id, date_validation, and commentaire_validation
    are automatically set by the workflow based on the user's role.
    """
    axe_id: int
    projet_id: int | None = None


class PublicationUpdate(BaseModel):
    titre: str | None = None
    resume: str | None = None
    type: PublicationType | None = None
    annee: int | None = None
    doi: str | None = None
    fichier_url: str | None = None
    date_publication: date | None = None
    classification: DataClassification | None = None
    statut_validation: ValidationStatus | None = None
    axe_id: int | None = None
    projet_id: int | None = None
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None


class PublicationResponse(PublicationBase):
    id: int
    axe_id: int
    projet_id: int | None = None
    statut_validation: ValidationStatus
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None
    
    model_config = ConfigDict(from_attributes=True)
