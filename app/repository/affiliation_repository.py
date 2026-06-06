from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.affiliation import Affiliation
from app.repository.axe_repository import get_axe_by_id
from app.repository.chercheur_repository import get_chercheur_by_id
from app.schemas.affiliation import AffiliationCreate


def get_affiliations(db: Session):
    return db.query(Affiliation).all()


def create_affiliation(db: Session, payload: AffiliationCreate):
    get_chercheur_by_id(db, payload.chercheur_id)
    get_axe_by_id(db, payload.axe_id)

    affiliation = Affiliation(
        chercheur_id=payload.chercheur_id,
        axe_id=payload.axe_id
    )

    db.add(affiliation)

    try:
        db.commit()
        db.refresh(affiliation)
        return affiliation
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Cette affiliation existe deja")


def delete_affiliation(db: Session, chercheur_id: int, axe_id: int):
    affiliation = (
        db.query(Affiliation)
        .filter(
            Affiliation.chercheur_id == chercheur_id,
            Affiliation.axe_id == axe_id
        )
        .first()
    )

    if not affiliation:
        raise HTTPException(status_code=404, detail="Affiliation introuvable")

    db.delete(affiliation)
    db.commit()
    return {"message": "Affiliation supprimee"}
