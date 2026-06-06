from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.chercheur import Chercheur
from app.repository.user_repository import get_user_by_id
from app.schemas.chercheur import ChercheurCreate, ChercheurUpdate


def get_chercheurs(db: Session):
    return db.query(Chercheur).all()


def get_chercheur_by_id(db: Session, chercheur_id: int):
    chercheur = db.query(Chercheur).filter(Chercheur.id == chercheur_id).first()
    if not chercheur:
        raise HTTPException(status_code=404, detail="Chercheur introuvable")
    return chercheur


def create_chercheur(db: Session, payload: ChercheurCreate):
    user = get_user_by_id(db, payload.id)
    if user.role != "chercheur":
        raise HTTPException(status_code=400, detail="L'utilisateur doit avoir le role chercheur")

    chercheur = Chercheur(
        id=payload.id,
        nom_complet=payload.nom_complet,
        titre=payload.titre,
        photo=payload.photo,
        institution=payload.institution
    )

    db.add(chercheur)

    try:
        db.commit()
        db.refresh(chercheur)
        return chercheur
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Ce profil chercheur existe deja")


def update_chercheur(db: Session, chercheur_id: int, payload: ChercheurUpdate):
    chercheur = get_chercheur_by_id(db, chercheur_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(chercheur, field, value)

    db.commit()
    db.refresh(chercheur)
    return chercheur


def delete_chercheur(db: Session, chercheur_id: int):
    chercheur = get_chercheur_by_id(db, chercheur_id)
    db.delete(chercheur)
    db.commit()
    return {"message": "Chercheur supprime"}
