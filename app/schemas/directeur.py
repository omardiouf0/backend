from pydantic import BaseModel, ConfigDict


class DirecteurBase(BaseModel):
    nom_complet: str
    titre: str | None = None
    photo: str | None = None
    institution: str | None = None
    email: str | None = None
    telephone: str | None = None
    scope: str | None = None


class DirecteurCreate(DirecteurBase):
    user_id: int | None = None


class DirecteurUpdate(BaseModel):
    nom_complet: str | None = None
    titre: str | None = None
    photo: str | None = None
    institution: str | None = None
    email: str | None = None
    telephone: str | None = None
    scope: str | None = None
    user_id: int | None = None


class DirecteurResponse(DirecteurBase):
    id: int
    user_id: int | None = None
    
    model_config = ConfigDict(from_attributes=True)
