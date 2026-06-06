from datetime import date
from pydantic import BaseModel, ConfigDict

from app.models.enums import DataClassification, ValidationStatus


class AxeBase(BaseModel):
    nom: str
    description: str | None = None
    thematique: str | None = None
    date_creation: date | None = None


class AxeCreate(AxeBase):
    pass


class AxeUpdate(BaseModel):
    nom: str | None = None
    description: str | None = None
    thematique: str | None = None
    date_creation: date | None = None


class AxeResponse(AxeBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)


class AxeDetailResponse(AxeResponse):
    """Axe avec les statistiques associées"""
    nombre_chercheurs: int = 0
    nombre_publications: int = 0
    nombre_projets: int = 0
    nombre_datasets: int = 0
    nombre_evenements: int = 0
    responsables: list[str] = []
