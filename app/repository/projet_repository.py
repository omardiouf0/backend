from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.projet import Projet
from app.schemas.projet import ProjetCreate, ProjetUpdate


def get_projets(db: Session):
    return db.query(Projet).all()


def get_projet_by_id(db: Session, projet_id: int):
    projet = db.query(Projet).filter(Projet.id == projet_id).first()
    if not projet:
        raise HTTPException(status_code=404, detail="Projet introuvable")
    return projet


def create_projet(db: Session, payload: ProjetCreate):
    projet = Projet(**payload.model_dump())
    db.add(projet)

    try:
        db.commit()
        db.refresh(projet)
        return projet
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Impossible de creer ce projet")


def update_projet(db: Session, projet_id: int, payload: ProjetUpdate):
    projet = get_projet_by_id(db, projet_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(projet, field, value)

    db.commit()
    db.refresh(projet)
    return projet


def delete_projet(db: Session, projet_id: int):
    projet = get_projet_by_id(db, projet_id)
    db.delete(projet)
    db.commit()
    return {"message": "Projet supprime"}
