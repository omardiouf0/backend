from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.rediger import Rediger
from app.repository.chercheur_repository import get_chercheur_by_id
from app.repository.publication_repository import get_publication_by_id
from app.schemas.rediger import RedigerCreate, RedigerUpdate


def get_redactions(db: Session):
    return db.query(Rediger).all()


def get_redaction_by_ids(db: Session, chercheur_id: int, publication_id: int):
    redaction = (
        db.query(Rediger)
        .filter(
            Rediger.chercheur_id == chercheur_id,
            Rediger.publication_id == publication_id
        )
        .first()
    )

    if not redaction:
        raise HTTPException(status_code=404, detail="Redaction introuvable")

    return redaction


def create_redaction(db: Session, payload: RedigerCreate):
    get_chercheur_by_id(db, payload.chercheur_id)
    get_publication_by_id(db, payload.publication_id)

    redaction = Rediger(
        chercheur_id=payload.chercheur_id,
        publication_id=payload.publication_id,
        est_auteur_principal=payload.est_auteur_principal,
        ordre_auteur=payload.ordre_auteur
    )

    db.add(redaction)

    try:
        db.commit()
        db.refresh(redaction)
        return redaction
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Cette redaction existe deja")


def update_redaction(
    db: Session,
    chercheur_id: int,
    publication_id: int,
    payload: RedigerUpdate
):
    redaction = get_redaction_by_ids(db, chercheur_id, publication_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(redaction, field, value)

    db.commit()
    db.refresh(redaction)
    return redaction


def delete_redaction(db: Session, chercheur_id: int, publication_id: int):
    redaction = get_redaction_by_ids(db, chercheur_id, publication_id)
    db.delete(redaction)
    db.commit()
    return {"message": "Redaction supprimee"}
