from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.supervision import Supervision
from app.repository.supervision_repository import (
    create_supervision,
    delete_supervision,
    get_supervision_by_ids,
    get_supervisions,
)
from app.schemas.supervision import SupervisionCreate, SupervisionResponse

router = APIRouter(prefix="/supervisions", tags=["supervisions"])


@router.get("/", response_model=PaginatedResponse[SupervisionResponse])
def read_supervisions(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister toutes les supervisions avec pagination."""
    query = db.query(Supervision)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{responsable_id}/{doctorant_id}", response_model=SupervisionResponse)
def read_supervision(
    responsable_id: int,
    doctorant_id: int,
    db: Session = Depends(get_db),
):
    return get_supervision_by_ids(db, responsable_id, doctorant_id)


@router.post("/", response_model=SupervisionResponse)
def add_supervision(
    payload: SupervisionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer une supervision - Réservé aux admins."""
    return create_supervision(db, payload)


@router.delete("/{responsable_id}/{doctorant_id}")
def remove_supervision(
    responsable_id: int,
    doctorant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer une supervision - Réservé aux admins."""
    return delete_supervision(db, responsable_id, doctorant_id)
