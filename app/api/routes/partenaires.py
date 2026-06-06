from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.partenaire import Partenaire
from app.repository.partenaire_repository import (
    create_partenaire,
    delete_partenaire,
    get_partenaire_by_id,
    get_partenaires,
    update_partenaire,
)
from app.schemas.partenaire import PartenaireCreate, PartenaireResponse, PartenaireUpdate

router = APIRouter(prefix="/partenaires", tags=["partenaires"])


@router.get("/", response_model=PaginatedResponse[PartenaireResponse])
def read_partenaires(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les partenaires - Accès public avec pagination."""
    query = db.query(Partenaire)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{partenaire_id}", response_model=PartenaireResponse)
def read_partenaire(partenaire_id: int, db: Session = Depends(get_db)):
    """Voir un partenaire - Accès public."""
    return get_partenaire_by_id(db, partenaire_id)


@router.post("/", response_model=PartenaireResponse)
def add_partenaire(
    payload: PartenaireCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer un partenaire - Réservé aux admins."""
    return create_partenaire(db, payload)


@router.put("/{partenaire_id}", response_model=PartenaireResponse)
def edit_partenaire(
    partenaire_id: int,
    payload: PartenaireUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Modifier un partenaire - Réservé aux admins."""
    return update_partenaire(db, partenaire_id, payload)


@router.delete("/{partenaire_id}")
def remove_partenaire(
    partenaire_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer un partenaire - Réservé aux admins."""
    return delete_partenaire(db, partenaire_id)
