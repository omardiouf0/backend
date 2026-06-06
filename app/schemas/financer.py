from decimal import Decimal
from pydantic import BaseModel, ConfigDict


class FinancerBase(BaseModel):
    montant: Decimal | None = None
    devise: str = "EUR"


class FinancerCreate(FinancerBase):
    bailleur_id: int
    projet_id: int


class FinancerUpdate(BaseModel):
    montant: Decimal | None = None
    devise: str | None = None


class FinancerResponse(FinancerBase):
    bailleur_id: int
    projet_id: int
    
    model_config = ConfigDict(from_attributes=True)
