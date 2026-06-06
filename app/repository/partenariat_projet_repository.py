from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.partenariat_projet import PartenariatProjet
from app.repository.partenaire_repository import get_partenaire_by_id
from app.repository.projet_repository import get_projet_by_id
from app.schemas.partenariat_projet import PartenariatProjetCreate


def get_partenariats_projets(db: Session):
    return db.query(PartenariatProjet).all()


def get_partenariat_projet_by_ids(db: Session, partenaire_id: int, projet_id: int):
    partenariat = (
        db.query(PartenariatProjet)
        .filter(
            PartenariatProjet.partenaire_id == partenaire_id,
            PartenariatProjet.projet_id == projet_id,
        )
        .first()
    )
    if not partenariat:
        raise HTTPException(status_code=404, detail="Partenariat projet introuvable")
    return partenariat


def create_partenariat_projet(db: Session, payload: PartenariatProjetCreate):
    get_partenaire_by_id(db, payload.partenaire_id)
    get_projet_by_id(db, payload.projet_id)

    partenariat = PartenariatProjet(**payload.model_dump())
    db.add(partenariat)

    try:
        db.commit()
        db.refresh(partenariat)
        return partenariat
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Ce partenariat existe deja")


def delete_partenariat_projet(db: Session, partenaire_id: int, projet_id: int):
    partenariat = get_partenariat_projet_by_ids(db, partenaire_id, projet_id)
    db.delete(partenariat)
    db.commit()
    return {"message": "Partenariat projet supprime"}
