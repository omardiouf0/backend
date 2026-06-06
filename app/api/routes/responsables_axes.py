from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.responsable_axe import ResponsableAxe
from app.repository.responsable_axe_repository import (
    create_responsable_axe,
    delete_responsable_axe,
    get_responsable_axe_by_id,
    get_responsables_axes,
    update_responsable_axe,
)
from app.schemas.responsable_axe import (
    ResponsableAxeCreate,
    ResponsableAxeResponse,
    ResponsableAxeUpdate,
)

router = APIRouter(prefix="/responsables-axes", tags=["responsables-axes"])


@router.get("/", response_model=PaginatedResponse[ResponsableAxeResponse])
def read_responsables_axes(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les responsables d'axes avec pagination."""
    query = db.query(ResponsableAxe)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{responsable_id}", response_model=ResponsableAxeResponse)
def read_responsable_axe(responsable_id: int, db: Session = Depends(get_db)):
    return get_responsable_axe_by_id(db, responsable_id)


@router.post("/", response_model=ResponsableAxeResponse)
def add_responsable_axe(
    payload: ResponsableAxeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer un responsable d'axe - Réservé aux admins."""
    return create_responsable_axe(db, payload)


@router.put("/{responsable_id}", response_model=ResponsableAxeResponse)
def edit_responsable_axe(
    responsable_id: int,
    payload: ResponsableAxeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Modifier un responsable d'axe - Réservé aux admins."""
    return update_responsable_axe(db, responsable_id, payload)


@router.delete("/{responsable_id}")
def remove_responsable_axe(
    responsable_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer un responsable d'axe - Réservé aux admins."""
    return delete_responsable_axe(db, responsable_id)
