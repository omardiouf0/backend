from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.axe import Axe
from app.repository.axe_repository import (
    create_axe,
    delete_axe,
    get_axe_by_id,
    get_axes,
    update_axe,
)
from app.schemas.axe import AxeCreate, AxeResponse, AxeUpdate

router = APIRouter(prefix="/axes", tags=["axes"])


@router.get("/", response_model=PaginatedResponse[AxeResponse])
def read_axes(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les axes (portails thématiques) - Accès public avec pagination."""
    query = db.query(Axe)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{axe_id}", response_model=AxeResponse)
def read_axe(axe_id: int, db: Session = Depends(get_db)):
    """Voir un axe - Accès public."""
    return get_axe_by_id(db, axe_id)


@router.post("/", response_model=AxeResponse)
def add_axe(
    payload: AxeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)  # Seuls les admins peuvent créer un axe
):
    """Créer un axe - Réservé aux admins."""
    return create_axe(db, payload)


@router.put("/{axe_id}", response_model=AxeResponse)
def edit_axe(
    axe_id: int,
    payload: AxeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)  # Seuls les admins peuvent modifier un axe
):
    """Modifier un axe - Réservé aux admins."""
    return update_axe(db, axe_id, payload)


@router.delete("/{axe_id}")
def remove_axe(
    axe_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)  # Seuls les admins peuvent supprimer un axe
):
    """Supprimer un axe - Réservé aux admins."""
    return delete_axe(db, axe_id)
