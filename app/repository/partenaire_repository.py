from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.partenaire import Partenaire
from app.repository.user_repository import get_user_by_id
from app.schemas.partenaire import PartenaireCreate, PartenaireUpdate


def get_partenaires(db: Session):
    return db.query(Partenaire).all()


def get_partenaire_by_id(db: Session, partenaire_id: int):
    partenaire = db.query(Partenaire).filter(Partenaire.id == partenaire_id).first()
    if not partenaire:
        raise HTTPException(status_code=404, detail="Partenaire introuvable")
    return partenaire


def create_partenaire(db: Session, payload: PartenaireCreate):
    user = get_user_by_id(db, payload.id)
    if user.role != "partenaire":
        raise HTTPException(status_code=400, detail="L'utilisateur doit avoir le role partenaire")

    partenaire = Partenaire(
        id=payload.id,
        organisation=payload.organisation,
        domaine_expertise=payload.domaine_expertise,
    )
    db.add(partenaire)

    try:
        db.commit()
        db.refresh(partenaire)
        return partenaire
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Ce profil partenaire existe deja")


def update_partenaire(db: Session, partenaire_id: int, payload: PartenaireUpdate):
    partenaire = get_partenaire_by_id(db, partenaire_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(partenaire, field, value)

    db.commit()
    db.refresh(partenaire)
    return partenaire


def delete_partenaire(db: Session, partenaire_id: int):
    partenaire = get_partenaire_by_id(db, partenaire_id)
    db.delete(partenaire)
    db.commit()
    return {"message": "Partenaire supprime"}
