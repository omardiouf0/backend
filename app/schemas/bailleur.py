from pydantic import BaseModel, ConfigDict

from app.models.enums import BailleurType


class BailleurBase(BaseModel):
    nom: str
    type: BailleurType | None = None
    pays: str | None = None
    site_web: str | None = None
    logo: str | None = None
    description: str | None = None


class BailleurCreate(BailleurBase):
    pass


class BailleurUpdate(BaseModel):
    nom: str | None = None
    type: BailleurType | None = None
    pays: str | None = None
    site_web: str | None = None
    logo: str | None = None
    description: str | None = None


class BailleurResponse(BailleurBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)
