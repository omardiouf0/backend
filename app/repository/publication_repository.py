from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.publication import Publication
from app.repository.axe_repository import get_axe_by_id
from app.schemas.publication import PublicationCreate, PublicationUpdate


def get_publications(db: Session):
    return db.query(Publication).all()


def get_publication_by_id(db: Session, publication_id: int):
    publication = db.query(Publication).filter(Publication.id == publication_id).first()
    if not publication:
        raise HTTPException(status_code=404, detail="Publication introuvable")
    return publication


def create_publication(db: Session, payload: PublicationCreate):
    get_axe_by_id(db, payload.axe_id)

    publication = Publication(
        titre=payload.titre,
        resume=payload.resume,
        type=payload.type,
        annee=payload.annee,
        doi=payload.doi,
        fichier_url=payload.fichier_url,
        axe_id=payload.axe_id
    )

    db.add(publication)

    try:
        db.commit()
        db.refresh(publication)
        return publication
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Impossible de creer cette publication")


def update_publication(db: Session, publication_id: int, payload: PublicationUpdate):
    publication = get_publication_by_id(db, publication_id)

    update_data = payload.model_dump(exclude_unset=True)

    if "axe_id" in update_data:
        if update_data["axe_id"] is None:
            raise HTTPException(status_code=400, detail="Une publication doit etre rattachee a un axe")
        get_axe_by_id(db, update_data["axe_id"])

    for field, value in update_data.items():
        setattr(publication, field, value)

    db.commit()
    db.refresh(publication)
    return publication


def delete_publication(db: Session, publication_id: int):
    publication = get_publication_by_id(db, publication_id)
    db.delete(publication)
    db.commit()
    return {"message": "Publication supprimee"}
