from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.directeur import Directeur
from app.repository.user_repository import get_user_by_id
from app.schemas.directeur import DirecteurCreate, DirecteurUpdate


def get_directeurs(db: Session):
    return db.query(Directeur).all()


def get_directeur_by_id(db: Session, directeur_id: int):
    directeur = db.query(Directeur).filter(Directeur.id == directeur_id).first()
    if not directeur:
        raise HTTPException(status_code=404, detail="Directeur introuvable")
    return directeur


def create_directeur(db: Session, payload: DirecteurCreate):
    user = get_user_by_id(db, payload.id)
    if user.role != "directeur":
        raise HTTPException(status_code=400, detail="L'utilisateur doit avoir le role directeur")

    directeur = Directeur(id=payload.id, scope=payload.scope)
    db.add(directeur)

    try:
        db.commit()
        db.refresh(directeur)
        return directeur
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Ce profil directeur existe deja")


def update_directeur(db: Session, directeur_id: int, payload: DirecteurUpdate):
    directeur = get_directeur_by_id(db, directeur_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(directeur, field, value)

    db.commit()
    db.refresh(directeur)
    return directeur


def delete_directeur(db: Session, directeur_id: int):
    directeur = get_directeur_by_id(db, directeur_id)
    db.delete(directeur)
    db.commit()
    return {"message": "Directeur supprime"}
