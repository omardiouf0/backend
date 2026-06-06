from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.axe import Axe
from app.schemas.axe import AxeCreate, AxeUpdate


def get_axes(db: Session):
    return db.query(Axe).all()


def get_axe_by_id(db: Session, axe_id: int):
    axe = db.query(Axe).filter(Axe.id == axe_id).first()
    if not axe:
        raise HTTPException(status_code=404, detail="Axe introuvable")
    return axe


def create_axe(db: Session, payload: AxeCreate):
    axe = Axe(
        nom=payload.nom,
        description=payload.description,
        thematique=payload.thematique
    )

    db.add(axe)

    try:
        db.commit()
        db.refresh(axe)
        return axe
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Impossible de creer cet axe")


def update_axe(db: Session, axe_id: int, payload: AxeUpdate):
    axe = get_axe_by_id(db, axe_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(axe, field, value)

    db.commit()
    db.refresh(axe)
    return axe


def delete_axe(db: Session, axe_id: int):
    axe = get_axe_by_id(db, axe_id)
    db.delete(axe)
    db.commit()
    return {"message": "Axe supprime"}
