from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.financer import Financer
from app.repository.financer_repository import (
    create_financement,
    delete_financement,
    get_financement_by_ids,
    get_financements,
    update_financement,
)
from app.schemas.financer import FinancerCreate, FinancerResponse, FinancerUpdate

router = APIRouter(prefix="/financements", tags=["financements"])


@router.get("/", response_model=PaginatedResponse[FinancerResponse])
def read_financements(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les financements avec pagination."""
    query = db.query(Financer)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{bailleur_id}/{projet_id}", response_model=FinancerResponse)
def read_financement(
    bailleur_id: int,
    projet_id: int,
    db: Session = Depends(get_db),
):
    return get_financement_by_ids(db, bailleur_id, projet_id)


@router.post("/", response_model=FinancerResponse)
def add_financement(
    payload: FinancerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer un financement - Réservé aux admins."""
    return create_financement(db, payload)


@router.put("/{bailleur_id}/{projet_id}", response_model=FinancerResponse)
def edit_financement(
    bailleur_id: int,
    projet_id: int,
    payload: FinancerUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Modifier un financement - Réservé aux admins."""
    return update_financement(db, bailleur_id, projet_id, payload)


@router.delete("/{bailleur_id}/{projet_id}")
def remove_financement(
    bailleur_id: int,
    projet_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer un financement - Réservé aux admins."""
    return delete_financement(db, bailleur_id, projet_id)
