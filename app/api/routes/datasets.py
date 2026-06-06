from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date

from app.api.deps import get_current_user, has_dataset_create, has_dataset_validate
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.dataset import Dataset
from app.models.enums import ValidationStatus
from app.repository.dataset_repository import (
    create_dataset,
    delete_dataset,
    get_dataset_by_id,
    get_datasets,
    update_dataset,
)
from app.schemas.dataset import DatasetCreate, DatasetResponse, DatasetUpdate
from app.services.workflow_service import WorkflowService
from app.services.rbac_service import RBACService

router = APIRouter(prefix="/datasets", tags=["datasets"])


@router.get("/", response_model=PaginatedResponse[DatasetResponse])
def read_datasets(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les datasets avec pagination."""
    query = db.query(Dataset)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{dataset_id}", response_model=DatasetResponse)
def read_dataset(dataset_id: int, db: Session = Depends(get_db)):
    return get_dataset_by_id(db, dataset_id)


@router.post("/", response_model=DatasetResponse)
def add_dataset(
    payload: DatasetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_dataset_create)
):
    """Créer un dataset.
    
    Workflow:
    - Chercheur/Admin/Directeur/Responsable: dataset direct (APPROVED)
    - Doctorant/Partenaire/Visiteur: validation obligatoire (PENDING)
    """
    # Create the dataset with default values from payload
    dataset_dict = payload.model_dump()
    
    # Apply workflow based on user role
    dataset = Dataset(**dataset_dict)
    
    # Set workflow status based on user role
    default_status = WorkflowService.get_default_validation_status(current_user)
    dataset.statut_validation = default_status
    
    # If auto-approved, set validation info
    if default_status == ValidationStatus.APPROVED:
        dataset.validateur_id = current_user.id
        dataset.date_validation = date.today()
        dataset.commentaire_validation = "Dataset direct - statut chercheur"
    
    db.add(dataset)
    db.commit()
    db.refresh(dataset)
    
    return dataset


@router.post("/{dataset_id}/validate", response_model=DatasetResponse)
def validate_dataset(
    dataset_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_dataset_validate)
):
    """Valider un dataset.
    
    Requiert la permission 'dataset.validate'.
    """
    dataset = get_dataset_by_id(db, dataset_id)
    
    # Check if user can validate this dataset
    if not WorkflowService.can_approve_dataset(db, current_user, dataset):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de valider ce dataset"
        )
    
    # Validate the dataset
    success = WorkflowService.validate_content(
        db, current_user, dataset, comment
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Échec de la validation"
        )
    
    return dataset


@router.post("/{dataset_id}/reject", response_model=DatasetResponse)
def reject_dataset(
    dataset_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_dataset_validate)
):
    """Rejeter un dataset.
    
    Requiert la permission 'dataset.validate'.
    """
    dataset = get_dataset_by_id(db, dataset_id)
    
    # Check if user can reject this dataset
    if not WorkflowService.can_approve_dataset(db, current_user, dataset):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de rejeter ce dataset"
        )
    
    # Reject the dataset
    success = WorkflowService.reject_content(
        db, current_user, dataset, comment
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Échec du rejet"
        )
    
    return dataset


@router.put("/{dataset_id}", response_model=DatasetResponse)
def edit_dataset(
    dataset_id: int,
    payload: DatasetUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_dataset_validate)
):
    """Modifier un dataset - Requiert permission dataset.update."""
    return update_dataset(db, dataset_id, payload)


@router.delete("/{dataset_id}")
def remove_dataset(
    dataset_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_dataset_validate)
):
    """Supprimer un dataset - Requiert permission dataset.delete."""
    return delete_dataset(db, dataset_id)
