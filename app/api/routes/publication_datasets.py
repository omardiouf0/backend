from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.publication_dataset import PublicationDataset
from app.repository.publication_dataset_repository import (
    create_publication_dataset,
    delete_publication_dataset,
    get_publication_dataset_by_ids,
    get_publication_datasets,
)
from app.schemas.publication_dataset import (
    PublicationDatasetCreate,
    PublicationDatasetResponse,
)

router = APIRouter(prefix="/publication-datasets", tags=["publication-datasets"])


@router.get("/", response_model=PaginatedResponse[PublicationDatasetResponse])
def read_publication_datasets(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister toutes les associations publication-dataset avec pagination."""
    query = db.query(PublicationDataset)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{publication_id}/{dataset_id}", response_model=PublicationDatasetResponse)
def read_publication_dataset(
    publication_id: int,
    dataset_id: int,
    db: Session = Depends(get_db),
):
    return get_publication_dataset_by_ids(db, publication_id, dataset_id)


@router.post("/", response_model=PublicationDatasetResponse)
def add_publication_dataset(
    payload: PublicationDatasetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer une association publication-dataset - Réservé aux admins."""
    return create_publication_dataset(db, payload)


@router.delete("/{publication_id}/{dataset_id}")
def remove_publication_dataset(
    publication_id: int,
    dataset_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer une association publication-dataset - Réservé aux admins."""
    return delete_publication_dataset(db, publication_id, dataset_id)
