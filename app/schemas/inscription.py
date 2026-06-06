from datetime import datetime
from pydantic import BaseModel, ConfigDict


class InscriptionCreate(BaseModel):
    user_id: int
    evenement_id: int
    statut: str | None = "confirmee"


class InscriptionUpdate(BaseModel):
    statut: str | None = None


class InscriptionResponse(BaseModel):
    user_id: int
    evenement_id: int
    date_inscription: datetime
    statut: str | None = None
    
    model_config = ConfigDict(from_attributes=True)
