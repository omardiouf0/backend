from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.affiliation import Affiliation
from app.repository.affiliation_repository import (
    create_affiliation,
    delete_affiliation,
    get_affiliations,
)
from app.schemas.affiliation import AffiliationCreate, AffiliationResponse

router = APIRouter(prefix="/affiliations", tags=["affiliations"])


@router.get("/", response_model=PaginatedResponse[AffiliationResponse])
def read_affiliations(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister toutes les affiliations avec pagination."""
    query = db.query(Affiliation)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.post("/", response_model=AffiliationResponse)
def add_affiliation(
    payload: AffiliationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)
):
    """Créer une affiliation - Réservé aux admins."""
    return create_affiliation(db, payload)


@router.delete("/{chercheur_id}/{axe_id}")
def remove_affiliation(
    chercheur_id: int,
    axe_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)
):
    """Supprimer une affiliation - Réservé aux admins."""
    return delete_affiliation(db, chercheur_id, axe_id)
