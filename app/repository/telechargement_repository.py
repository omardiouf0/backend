from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.telechargement import Telechargement
from app.repository.dataset_repository import get_dataset_by_id
from app.repository.user_repository import get_user_by_id
from app.schemas.telechargement import TelechargementCreate


def get_telechargements(db: Session):
    return db.query(Telechargement).all()


def get_telechargement_by_id(db: Session, telechargement_id: int):
    telechargement = (
        db.query(Telechargement)
        .filter(Telechargement.id == telechargement_id)
        .first()
    )
    if not telechargement:
        raise HTTPException(status_code=404, detail="Telechargement introuvable")
    return telechargement


def create_telechargement(db: Session, payload: TelechargementCreate):
    get_user_by_id(db, payload.user_id)
    get_dataset_by_id(db, payload.dataset_id)

    telechargement = Telechargement(**payload.model_dump())
    db.add(telechargement)

    try:
        db.commit()
        db.refresh(telechargement)
        return telechargement
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Impossible de tracer ce telechargement")


def delete_telechargement(db: Session, telechargement_id: int):
    telechargement = get_telechargement_by_id(db, telechargement_id)
    db.delete(telechargement)
    db.commit()
    return {"message": "Telechargement supprime"}
