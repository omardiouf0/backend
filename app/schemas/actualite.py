"""Schemas Pydantic pour les Actualités."""
from datetime import date
from pydantic import BaseModel, ConfigDict

from app.models.enums import DataClassification, ValidationStatus


class ActualiteBase(BaseModel):
    """Base schema pour les actualités (sans champs workflow)."""
    titre: str
    contenu: str
    image_url: str | None = None
    # Champs de traduction
    titre_en: str | None = None
    contenu_en: str | None = None


class ActualiteCreate(ActualiteBase):
    """Schema pour créer une actualité.
    
    Note: statut_validation, validateur_id, date_validation, et commentaire_validation
    sont automatiquement définis par le workflow basé sur le rôle de l'utilisateur.
    """
    classification: DataClassification = DataClassification.PUBLIC


class ActualiteUpdate(BaseModel):
    """Schema pour mettre à jour une actualité."""
    titre: str | None = None
    contenu: str | None = None
    image_url: str | None = None
    # Champs de traduction
    titre_en: str | None = None
    contenu_en: str | None = None
    statut_validation: ValidationStatus | None = None
    date_publication: date | None = None
    date_mise_a_jour: date | None = None
    classification: DataClassification | None = None
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None


class ActualiteResponse(ActualiteBase):
    """Schema pour la réponse d'une actualité (lecture)."""
    id: int
    auteur_id: int | None = None
    date_publication: date
    date_creation: date
    date_mise_a_jour: date | None = None
    statut_validation: ValidationStatus
    validateur_id: int | None = None
    date_validation: date | None = None
    commentaire_validation: str | None = None
    classification: DataClassification
    
    model_config = ConfigDict(from_attributes=True)
