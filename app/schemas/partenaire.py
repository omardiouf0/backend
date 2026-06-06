from pydantic import BaseModel, ConfigDict

from app.models.enums import PartenaireType


class PartenaireBase(BaseModel):
    nom: str
    type: PartenaireType | None = None
    domaine_expertise: str | None = None
    pays: str | None = None
    site_web: str | None = None
    logo: str | None = None
    description: str | None = None
    date_partenariat: str | None = None


class PartenaireCreate(PartenaireBase):
    pass


class PartenaireUpdate(BaseModel):
    nom: str | None = None
    type: PartenaireType | None = None
    domaine_expertise: str | None = None
    pays: str | None = None
    site_web: str | None = None
    logo: str | None = None
    description: str | None = None
    date_partenariat: str | None = None


class PartenaireResponse(PartenaireBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)
