from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.participer_projet import ParticiperProjet
from app.repository.chercheur_repository import get_chercheur_by_id
from app.repository.projet_repository import get_projet_by_id
from app.schemas.participer_projet import ParticiperProjetCreate, ParticiperProjetUpdate


def get_participations_projets(db: Session):
    return db.query(ParticiperProjet).all()


def get_participation_projet_by_ids(db: Session, chercheur_id: int, projet_id: int):
    participation = (
        db.query(ParticiperProjet)
        .filter(
            ParticiperProjet.chercheur_id == chercheur_id,
            ParticiperProjet.projet_id == projet_id,
        )
        .first()
    )
    if not participation:
        raise HTTPException(status_code=404, detail="Participation projet introuvable")
    return participation


def create_participation_projet(db: Session, payload: ParticiperProjetCreate):
    get_chercheur_by_id(db, payload.chercheur_id)
    get_projet_by_id(db, payload.projet_id)

    participation = ParticiperProjet(**payload.model_dump())
    db.add(participation)

    try:
        db.commit()
        db.refresh(participation)
        return participation
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Cette participation existe deja")


def update_participation_projet(
    db: Session,
    chercheur_id: int,
    projet_id: int,
    payload: ParticiperProjetUpdate,
):
    participation = get_participation_projet_by_ids(db, chercheur_id, projet_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(participation, field, value)

    db.commit()
    db.refresh(participation)
    return participation


def delete_participation_projet(db: Session, chercheur_id: int, projet_id: int):
    participation = get_participation_projet_by_ids(db, chercheur_id, projet_id)
    db.delete(participation)
    db.commit()
    return {"message": "Participation projet supprimee"}
