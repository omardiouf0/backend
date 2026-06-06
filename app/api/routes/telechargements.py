from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.telechargement import Telechargement
from app.repository.telechargement_repository import (
    create_telechargement,
    delete_telechargement,
    get_telechargement_by_id,
    get_telechargements,
)
from app.schemas.telechargement import TelechargementCreate, TelechargementResponse

router = APIRouter(prefix="/telechargements", tags=["telechargements"])


@router.get("/", response_model=PaginatedResponse[TelechargementResponse])
def read_telechargements(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les téléchargements avec pagination."""
    query = db.query(Telechargement)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{telechargement_id}", response_model=TelechargementResponse)
def read_telechargement(telechargement_id: int, db: Session = Depends(get_db)):
    return get_telechargement_by_id(db, telechargement_id)


@router.post("/", response_model=TelechargementResponse)
def add_telechargement(
    payload: TelechargementCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer un téléchargement - Réservé aux admins."""
    return create_telechargement(db, payload)


@router.delete("/{telechargement_id}")
def remove_telechargement(
    telechargement_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer un téléchargement - Réservé aux admins."""
    return delete_telechargement(db, telechargement_id)
