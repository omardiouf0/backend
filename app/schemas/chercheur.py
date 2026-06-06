from datetime import date
from pydantic import BaseModel, ConfigDict

from app.models.enums import UserRole


class ChercheurBase(BaseModel):
    nom_complet: str
    titre: str | None = None
    photo: str | None = None
    institution: str | None = None
    email: str | None = None
    telephone: str | None = None
    specialite: str | None = None
    date_naissance: date | None = None


class ChercheurCreate(ChercheurBase):
    user_id: int | None = None
    axe_id: int | None = None


class ChercheurUpdate(BaseModel):
    nom_complet: str | None = None
    titre: str | None = None
    photo: str | None = None
    institution: str | None = None
    email: str | None = None
    telephone: str | None = None
    specialite: str | None = None
    date_naissance: date | None = None
    user_id: int | None = None
    axe_id: int | None = None


class ChercheurResponse(ChercheurBase):
    id: int
    user_id: int | None = None
    axe_id: int | None = None
    
    model_config = ConfigDict(from_attributes=True)
