from pydantic import BaseModel, ConfigDict


class ParticiperProjetBase(BaseModel):
    role_projet: str | None = None


class ParticiperProjetCreate(ParticiperProjetBase):
    chercheur_id: int
    projet_id: int


class ParticiperProjetUpdate(BaseModel):
    role_projet: str | None = None


class ParticiperProjetResponse(ParticiperProjetBase):
    chercheur_id: int
    projet_id: int
    
    model_config = ConfigDict(from_attributes=True)
