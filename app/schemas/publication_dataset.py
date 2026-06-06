from pydantic import BaseModel, ConfigDict


class PublicationDatasetCreate(BaseModel):
    publication_id: int
    dataset_id: int


class PublicationDatasetUpdate(BaseModel):
    pass  # Pas de champs à mettre à jour pour cette table de jointure


class PublicationDatasetResponse(BaseModel):
    publication_id: int
    dataset_id: int
    
    model_config = ConfigDict(from_attributes=True)
