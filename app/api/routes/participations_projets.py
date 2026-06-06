from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.participer_projet import ParticiperProjet
from app.repository.participer_projet_repository import (
    create_participation_projet,
    delete_participation_projet,
    get_participation_projet_by_ids,
    get_participations_projets,
    update_participation_projet,
)
from app.schemas.participer_projet import (
    ParticiperProjetCreate,
    ParticiperProjetResponse,
    ParticiperProjetUpdate,
)

router = APIRouter(prefix="/participations-projets", tags=["participations-projets"])


@router.get("/", response_model=PaginatedResponse[ParticiperProjetResponse])
def read_participations_projets(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister toutes les participations projets avec pagination."""
    query = db.query(ParticiperProjet)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{chercheur_id}/{projet_id}", response_model=ParticiperProjetResponse)
def read_participation_projet(
    chercheur_id: int,
    projet_id: int,
    db: Session = Depends(get_db),
):
    return get_participation_projet_by_ids(db, chercheur_id, projet_id)


@router.post("/", response_model=ParticiperProjetResponse)
def add_participation_projet(
    payload: ParticiperProjetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer une participation projet - Réservé aux admins."""
    return create_participation_projet(db, payload)


@router.put("/{chercheur_id}/{projet_id}", response_model=ParticiperProjetResponse)
def edit_participation_projet(
    chercheur_id: int,
    projet_id: int,
    payload: ParticiperProjetUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Modifier une participation projet - Réservé aux admins."""
    return update_participation_projet(db, chercheur_id, projet_id, payload)


@router.delete("/{chercheur_id}/{projet_id}")
def remove_participation_projet(
    chercheur_id: int,
    projet_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer une participation projet - Réservé aux admins."""
    return delete_participation_projet(db, chercheur_id, projet_id)
