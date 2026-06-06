from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.evenement import Evenement
from app.schemas.evenement import EvenementCreate, EvenementUpdate


def get_evenements(db: Session):
    return db.query(Evenement).all()


def get_evenement_by_id(db: Session, evenement_id: int):
    evenement = db.query(Evenement).filter(Evenement.id == evenement_id).first()
    if not evenement:
        raise HTTPException(status_code=404, detail="Evenement introuvable")
    return evenement


def create_evenement(db: Session, payload: EvenementCreate):
    evenement = Evenement(**payload.model_dump())
    db.add(evenement)

    try:
        db.commit()
        db.refresh(evenement)
        return evenement
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Impossible de creer cet evenement")


def update_evenement(db: Session, evenement_id: int, payload: EvenementUpdate):
    evenement = get_evenement_by_id(db, evenement_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(evenement, field, value)

    db.commit()
    db.refresh(evenement)
    return evenement


def delete_evenement(db: Session, evenement_id: int):
    evenement = get_evenement_by_id(db, evenement_id)
    db.delete(evenement)
    db.commit()
    return {"message": "Evenement supprime"}
