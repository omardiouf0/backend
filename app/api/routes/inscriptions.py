from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.inscription import Inscription
from app.repository.inscription_repository import (
    create_inscription,
    delete_inscription,
    get_inscription_by_ids,
    get_inscriptions,
    update_inscription,
)
from app.schemas.inscription import InscriptionCreate, InscriptionResponse, InscriptionUpdate

router = APIRouter(prefix="/inscriptions", tags=["inscriptions"])


@router.get("/", response_model=PaginatedResponse[InscriptionResponse])
def read_inscriptions(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister toutes les inscriptions avec pagination."""
    query = db.query(Inscription)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{user_id}/{evenement_id}", response_model=InscriptionResponse)
def read_inscription(
    user_id: int,
    evenement_id: int,
    db: Session = Depends(get_db),
):
    return get_inscription_by_ids(db, user_id, evenement_id)


@router.post("/", response_model=InscriptionResponse)
def add_inscription(
    payload: InscriptionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer une inscription - Réservé aux admins."""
    return create_inscription(db, payload)


@router.put("/{user_id}/{evenement_id}", response_model=InscriptionResponse)
def edit_inscription(
    user_id: int,
    evenement_id: int,
    payload: InscriptionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Modifier une inscription - Réservé aux admins."""
    return update_inscription(db, user_id, evenement_id, payload)


@router.delete("/{user_id}/{evenement_id}")
def remove_inscription(
    user_id: int,
    evenement_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer une inscription - Réservé aux admins."""
    return delete_inscription(db, user_id, evenement_id)
