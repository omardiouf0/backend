from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Annotated

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.chercheur import Chercheur
from app.repository.chercheur_repository import (
    create_chercheur,
    delete_chercheur,
    get_chercheur_by_id,
    get_chercheurs,
    update_chercheur,
)
from app.schemas.chercheur import ChercheurCreate, ChercheurResponse, ChercheurUpdate

router = APIRouter(prefix="/chercheurs", tags=["chercheurs"])


@router.get("/", response_model=PaginatedResponse[ChercheurResponse])
def read_chercheurs(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les chercheurs avec pagination - Accès public."""
    from sqlalchemy import select
    query = db.query(Chercheur)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{chercheur_id}", response_model=ChercheurResponse)
def read_chercheur(chercheur_id: int, db: Session = Depends(get_db)):
    """Voir un chercheur - Accès public."""
    return get_chercheur_by_id(db, chercheur_id)


@router.post("/", response_model=ChercheurResponse)
def add_chercheur(
    payload: ChercheurCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)  # Seuls les admins peuvent créer un chercheur
):
    """Créer un chercheur - Réservé aux admins."""
    return create_chercheur(db, payload)


@router.put("/{chercheur_id}", response_model=ChercheurResponse)
def edit_chercheur(
    chercheur_id: int,
    payload: ChercheurUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)  # Seuls les admins peuvent modifier un chercheur
):
    """Modifier un chercheur - Réservé aux admins."""
    return update_chercheur(db, chercheur_id, payload)


@router.delete("/{chercheur_id}")
def remove_chercheur(
    chercheur_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)  # Seuls les admins peuvent supprimer un chercheur
):
    """Supprimer un chercheur - Réservé aux admins."""
    return delete_chercheur(db, chercheur_id)
