from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.partenariat_projet import PartenariatProjet
from app.repository.partenariat_projet_repository import (
    create_partenariat_projet,
    delete_partenariat_projet,
    get_partenariat_projet_by_ids,
    get_partenariats_projets,
)
from app.schemas.partenariat_projet import (
    PartenariatProjetCreate,
    PartenariatProjetResponse,
)

router = APIRouter(prefix="/partenariats-projets", tags=["partenariats-projets"])


@router.get("/", response_model=PaginatedResponse[PartenariatProjetResponse])
def read_partenariats_projets(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les partenariats projets avec pagination."""
    query = db.query(PartenariatProjet)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{partenaire_id}/{projet_id}", response_model=PartenariatProjetResponse)
def read_partenariat_projet(
    partenaire_id: int,
    projet_id: int,
    db: Session = Depends(get_db),
):
    return get_partenariat_projet_by_ids(db, partenaire_id, projet_id)


@router.post("/", response_model=PartenariatProjetResponse)
def add_partenariat_projet(
    payload: PartenariatProjetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer un partenariat projet - Réservé aux admins."""
    return create_partenariat_projet(db, payload)


@router.delete("/{partenaire_id}/{projet_id}")
def remove_partenariat_projet(
    partenaire_id: int,
    projet_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer un partenariat projet - Réservé aux admins."""
    return delete_partenariat_projet(db, partenaire_id, projet_id)
