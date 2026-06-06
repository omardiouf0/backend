from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.bailleur import Bailleur
from app.repository.bailleur_repository import (
    create_bailleur,
    delete_bailleur,
    get_bailleur_by_id,
    get_bailleurs,
    update_bailleur,
)
from app.schemas.bailleur import BailleurCreate, BailleurResponse, BailleurUpdate

router = APIRouter(prefix="/bailleurs", tags=["bailleurs"])


@router.get("/", response_model=PaginatedResponse[BailleurResponse])
def read_bailleurs(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les bailleurs - Accès public avec pagination."""
    query = db.query(Bailleur)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{bailleur_id}", response_model=BailleurResponse)
def read_bailleur(bailleur_id: int, db: Session = Depends(get_db)):
    """Voir un bailleur - Accès public."""
    return get_bailleur_by_id(db, bailleur_id)


@router.post("/", response_model=BailleurResponse)
def add_bailleur(
    payload: BailleurCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer un bailleur - Réservé aux admins."""
    return create_bailleur(db, payload)


@router.put("/{bailleur_id}", response_model=BailleurResponse)
def edit_bailleur(
    bailleur_id: int,
    payload: BailleurUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Modifier un bailleur - Réservé aux admins."""
    return update_bailleur(db, bailleur_id, payload)


@router.delete("/{bailleur_id}")
def remove_bailleur(
    bailleur_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer un bailleur - Réservé aux admins."""
    return delete_bailleur(db, bailleur_id)
