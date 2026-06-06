from pydantic import BaseModel, ConfigDict


class RedigerBase(BaseModel):
    est_auteur_principal: bool = False
    ordre_auteur: int | None = None


class RedigerCreate(RedigerBase):
    chercheur_id: int
    publication_id: int


class RedigerUpdate(BaseModel):
    est_auteur_principal: bool | None = None
    ordre_auteur: int | None = None


class RedigerResponse(RedigerBase):
    chercheur_id: int
    publication_id: int
    
    model_config = ConfigDict(from_attributes=True)
