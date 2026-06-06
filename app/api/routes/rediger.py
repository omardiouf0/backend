from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.rediger import Rediger
from app.repository.rediger_repository import (
    create_redaction,
    delete_redaction,
    get_redaction_by_ids,
    get_redactions,
    update_redaction,
)
from app.schemas.rediger import RedigerCreate, RedigerResponse, RedigerUpdate

router = APIRouter(prefix="/redactions", tags=["redactions"])


@router.get("/", response_model=PaginatedResponse[RedigerResponse])
def read_redactions(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister toutes les rédactions avec pagination."""
    query = db.query(Rediger)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{chercheur_id}/{publication_id}", response_model=RedigerResponse)
def read_redaction(
    chercheur_id: int,
    publication_id: int,
    db: Session = Depends(get_db)
):
    return get_redaction_by_ids(db, chercheur_id, publication_id)


@router.post("/", response_model=RedigerResponse)
def add_redaction(
    payload: RedigerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)
):
    """Créer une association chercheur-publication - Réservé aux admins."""
    return create_redaction(db, payload)


@router.put("/{chercheur_id}/{publication_id}", response_model=RedigerResponse)
def edit_redaction(
    chercheur_id: int,
    publication_id: int,
    payload: RedigerUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)
):
    """Modifier une association chercheur-publication - Réservé aux admins."""
    return update_redaction(db, chercheur_id, publication_id, payload)


@router.delete("/{chercheur_id}/{publication_id}")
def remove_redaction(
    chercheur_id: int,
    publication_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)
):
    """Supprimer une association chercheur-publication - Réservé aux admins."""
    return delete_redaction(db, chercheur_id, publication_id)
