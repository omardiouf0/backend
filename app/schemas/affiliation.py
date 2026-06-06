from pydantic import BaseModel, ConfigDict


class AffiliationCreate(BaseModel):
    chercheur_id: int
    axe_id: int


class AffiliationUpdate(BaseModel):
    pass  # Pas de champs à mettre à jour pour cette table de jointure


class AffiliationResponse(BaseModel):
    chercheur_id: int
    axe_id: int
    
    model_config = ConfigDict(from_attributes=True)
