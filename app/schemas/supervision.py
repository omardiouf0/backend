from pydantic import BaseModel, ConfigDict


class SupervisionCreate(BaseModel):
    chercheur_id: int
    doctorant_id: int


class SupervisionUpdate(BaseModel):
    pass  # Pas de champs à mettre à jour pour cette table de jointure


class SupervisionResponse(BaseModel):
    chercheur_id: int
    doctorant_id: int
    
    model_config = ConfigDict(from_attributes=True)
