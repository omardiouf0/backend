from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.responsable_axe import ResponsableAxe
from app.repository.axe_repository import get_axe_by_id
from app.repository.chercheur_repository import get_chercheur_by_id
from app.schemas.responsable_axe import ResponsableAxeCreate, ResponsableAxeUpdate


def get_responsables_axes(db: Session):
    return db.query(ResponsableAxe).all()


def get_responsable_axe_by_id(db: Session, responsable_id: int):
    responsable_axe = (
        db.query(ResponsableAxe)
        .filter(ResponsableAxe.id == responsable_id)
        .first()
    )
    if not responsable_axe:
        raise HTTPException(status_code=404, detail="Responsable d'axe introuvable")
    return responsable_axe


def create_responsable_axe(db: Session, payload: ResponsableAxeCreate):
    get_chercheur_by_id(db, payload.id)
    get_axe_by_id(db, payload.axe_id)

    responsable_axe = ResponsableAxe(id=payload.id, axe_id=payload.axe_id)
    db.add(responsable_axe)

    try:
        db.commit()
        db.refresh(responsable_axe)
        return responsable_axe
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Responsable d'axe deja existant")


def update_responsable_axe(db: Session, responsable_id: int, payload: ResponsableAxeUpdate):
    responsable_axe = get_responsable_axe_by_id(db, responsable_id)

    update_data = payload.model_dump(exclude_unset=True)
    if "axe_id" in update_data and update_data["axe_id"] is not None:
        get_axe_by_id(db, update_data["axe_id"])

    for field, value in update_data.items():
        setattr(responsable_axe, field, value)

    try:
        db.commit()
        db.refresh(responsable_axe)
        return responsable_axe
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Cet axe a deja un responsable")


def delete_responsable_axe(db: Session, responsable_id: int):
    responsable_axe = get_responsable_axe_by_id(db, responsable_id)
    db.delete(responsable_axe)
    db.commit()
    return {"message": "Responsable d'axe supprime"}
