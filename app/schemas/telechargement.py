from datetime import datetime
from pydantic import BaseModel, ConfigDict


class TelechargementCreate(BaseModel):
    user_id: int
    dataset_id: int


class TelechargementResponse(BaseModel):
    id: int
    user_id: int
    dataset_id: int
    date_dl: datetime
    
    model_config = ConfigDict(from_attributes=True)
