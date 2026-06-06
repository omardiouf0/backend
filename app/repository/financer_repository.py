from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.financer import Financer
from app.repository.bailleur_repository import get_bailleur_by_id
from app.repository.projet_repository import get_projet_by_id
from app.schemas.financer import FinancerCreate, FinancerUpdate


def get_financements(db: Session):
    return db.query(Financer).all()


def get_financement_by_ids(db: Session, bailleur_id: int, projet_id: int):
    financement = (
        db.query(Financer)
        .filter(
            Financer.bailleur_id == bailleur_id,
            Financer.projet_id == projet_id,
        )
        .first()
    )
    if not financement:
        raise HTTPException(status_code=404, detail="Financement introuvable")
    return financement


def create_financement(db: Session, payload: FinancerCreate):
    get_bailleur_by_id(db, payload.bailleur_id)
    get_projet_by_id(db, payload.projet_id)

    financement = Financer(**payload.model_dump())
    db.add(financement)

    try:
        db.commit()
        db.refresh(financement)
        return financement
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Ce financement existe deja")


def update_financement(
    db: Session,
    bailleur_id: int,
    projet_id: int,
    payload: FinancerUpdate,
):
    financement = get_financement_by_ids(db, bailleur_id, projet_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(financement, field, value)

    db.commit()
    db.refresh(financement)
    return financement


def delete_financement(db: Session, bailleur_id: int, projet_id: int):
    financement = get_financement_by_ids(db, bailleur_id, projet_id)
    db.delete(financement)
    db.commit()
    return {"message": "Financement supprime"}
