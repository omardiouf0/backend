from datetime import date
from pydantic import BaseModel, ConfigDict


class ResponsableAxeBase(BaseModel):
    date_debut: date | None = None
    date_fin: date | None = None


class ResponsableAxeCreate(ResponsableAxeBase):
    chercheur_id: int
    axe_id: int


class ResponsableAxeUpdate(BaseModel):
    date_debut: date | None = None
    date_fin: date | None = None


class ResponsableAxeResponse(ResponsableAxeBase):
    chercheur_id: int
    axe_id: int
    
    model_config = ConfigDict(from_attributes=True)
