from datetime import datetime
from typing import Any
from pydantic import BaseModel, ConfigDict


class SimulationCreate(BaseModel):
    type: str | None = None
    parametres: dict[str, Any] | None = None
    resultats: str | None = None
    user_id: int


class SimulationUpdate(BaseModel):
    type: str | None = None
    parametres: dict[str, Any] | None = None
    resultats: str | None = None
    user_id: int | None = None


class SimulationResponse(BaseModel):
    id: int
    type: str | None = None
    parametres: dict[str, Any] | None = None
    resultats: str | None = None
    date_execution: datetime
    user_id: int
    
    model_config = ConfigDict(from_attributes=True)
