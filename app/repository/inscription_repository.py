from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.inscription import Inscription
from app.repository.evenement_repository import get_evenement_by_id
from app.repository.user_repository import get_user_by_id
from app.schemas.inscription import InscriptionCreate, InscriptionUpdate


def get_inscriptions(db: Session):
    return db.query(Inscription).all()


def get_inscription_by_ids(db: Session, user_id: int, evenement_id: int):
    inscription = (
        db.query(Inscription)
        .filter(
            Inscription.user_id == user_id,
            Inscription.evenement_id == evenement_id,
        )
        .first()
    )
    if not inscription:
        raise HTTPException(status_code=404, detail="Inscription introuvable")
    return inscription


def create_inscription(db: Session, payload: InscriptionCreate):
    get_user_by_id(db, payload.user_id)
    get_evenement_by_id(db, payload.evenement_id)

    inscription = Inscription(**payload.model_dump())
    db.add(inscription)

    try:
        db.commit()
        db.refresh(inscription)
        return inscription
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Cette inscription existe deja")


def update_inscription(
    db: Session,
    user_id: int,
    evenement_id: int,
    payload: InscriptionUpdate,
):
    inscription = get_inscription_by_ids(db, user_id, evenement_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(inscription, field, value)

    db.commit()
    db.refresh(inscription)
    return inscription


def delete_inscription(db: Session, user_id: int, evenement_id: int):
    inscription = get_inscription_by_ids(db, user_id, evenement_id)
    db.delete(inscription)
    db.commit()
    return {"message": "Inscription supprimee"}
