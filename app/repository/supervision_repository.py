from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.supervision import Supervision
from app.repository.chercheur_repository import get_chercheur_by_id
from app.repository.responsable_axe_repository import get_responsable_axe_by_id
from app.schemas.supervision import SupervisionCreate


def get_supervisions(db: Session):
    return db.query(Supervision).all()


def get_supervision_by_ids(db: Session, responsable_id: int, doctorant_id: int):
    supervision = (
        db.query(Supervision)
        .filter(
            Supervision.responsable_id == responsable_id,
            Supervision.doctorant_id == doctorant_id,
        )
        .first()
    )
    if not supervision:
        raise HTTPException(status_code=404, detail="Supervision introuvable")
    return supervision


def create_supervision(db: Session, payload: SupervisionCreate):
    get_responsable_axe_by_id(db, payload.responsable_id)
    get_chercheur_by_id(db, payload.doctorant_id)

    supervision = Supervision(**payload.model_dump())
    db.add(supervision)

    try:
        db.commit()
        db.refresh(supervision)
        return supervision
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Cette supervision existe deja")


def delete_supervision(db: Session, responsable_id: int, doctorant_id: int):
    supervision = get_supervision_by_ids(db, responsable_id, doctorant_id)
    db.delete(supervision)
    db.commit()
    return {"message": "Supervision supprimee"}
