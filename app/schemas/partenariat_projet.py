from pydantic import BaseModel, ConfigDict


class PartenariatProjetBase(BaseModel):
    axe_id: int | None = None


class PartenariatProjetCreate(PartenariatProjetBase):
    partenaire_id: int
    projet_id: int


class PartenariatProjetUpdate(BaseModel):
    axe_id: int | None = None


class PartenariatProjetResponse(PartenariatProjetBase):
    partenaire_id: int
    projet_id: int
    
    model_config = ConfigDict(from_attributes=True)
