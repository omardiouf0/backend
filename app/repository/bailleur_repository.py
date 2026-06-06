from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.bailleur import Bailleur
from app.schemas.bailleur import BailleurCreate, BailleurUpdate


def get_bailleurs(db: Session):
    return db.query(Bailleur).all()


def get_bailleur_by_id(db: Session, bailleur_id: int):
    bailleur = db.query(Bailleur).filter(Bailleur.id == bailleur_id).first()
    if not bailleur:
        raise HTTPException(status_code=404, detail="Bailleur introuvable")
    return bailleur


def create_bailleur(db: Session, payload: BailleurCreate):
    bailleur = Bailleur(**payload.model_dump())
    db.add(bailleur)

    try:
        db.commit()
        db.refresh(bailleur)
        return bailleur
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Impossible de creer ce bailleur")


def update_bailleur(db: Session, bailleur_id: int, payload: BailleurUpdate):
    bailleur = get_bailleur_by_id(db, bailleur_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(bailleur, field, value)

    db.commit()
    db.refresh(bailleur)
    return bailleur


def delete_bailleur(db: Session, bailleur_id: int):
    bailleur = get_bailleur_by_id(db, bailleur_id)
    db.delete(bailleur)
    db.commit()
    return {"message": "Bailleur supprime"}
