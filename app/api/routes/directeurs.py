from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.directeur import Directeur
from app.repository.directeur_repository import (
    create_directeur,
    delete_directeur,
    get_directeur_by_id,
    get_directeurs,
    update_directeur,
)
from app.schemas.directeur import DirecteurCreate, DirecteurResponse, DirecteurUpdate

router = APIRouter(prefix="/directeurs", tags=["directeurs"])


@router.get("/", response_model=PaginatedResponse[DirecteurResponse])
def read_directeurs(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les directeurs - Accès public avec pagination."""
    query = db.query(Directeur)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{directeur_id}", response_model=DirecteurResponse)
def read_directeur(directeur_id: int, db: Session = Depends(get_db)):
    """Voir un directeur - Accès public."""
    return get_directeur_by_id(db, directeur_id)


@router.post("/", response_model=DirecteurResponse)
def add_directeur(
    payload: DirecteurCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer un directeur - Réservé aux admins."""
    return create_directeur(db, payload)


@router.put("/{directeur_id}", response_model=DirecteurResponse)
def edit_directeur(
    directeur_id: int,
    payload: DirecteurUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Modifier un directeur - Réservé aux admins."""
    return update_directeur(db, directeur_id, payload)


@router.delete("/{directeur_id}")
def remove_directeur(
    directeur_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer un directeur - Réservé aux admins."""
    return delete_directeur(db, directeur_id)
