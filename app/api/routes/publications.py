from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date

from app.api.deps import get_current_user, has_publication_create, has_publication_validate
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.publication import Publication
from app.models.enums import ValidationStatus
from app.repository.publication_repository import (
    create_publication,
    delete_publication,
    get_publication_by_id,
    get_publications,
    update_publication,
)
from app.schemas.publication import PublicationCreate, PublicationResponse, PublicationUpdate
from app.services.workflow_service import WorkflowService
from app.services.rbac_service import RBACService

router = APIRouter(prefix="/publications", tags=["publications"])


@router.get("/", response_model=PaginatedResponse[PublicationResponse])
def read_publications(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister toutes les publications avec pagination."""
    query = db.query(Publication)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{publication_id}", response_model=PublicationResponse)
def read_publication(publication_id: int, db: Session = Depends(get_db)):
    return get_publication_by_id(db, publication_id)


@router.post("/", response_model=PublicationResponse)
def add_publication(
    payload: PublicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_publication_create)
):
    """Créer une publication.
    
    Workflow:
    - Chercheur/Admin/Directeur/Responsable: publication directe (APPROVED)
    - Doctorant/Partenaire/Visiteur: validation obligatoire (PENDING)
    """
    # Create the publication with default values from payload
    publication_dict = payload.model_dump()
    
    # Apply workflow based on user role
    publication = Publication(**publication_dict)
    
    # Set workflow status based on user role
    default_status = WorkflowService.get_default_validation_status(current_user)
    publication.statut_validation = default_status
    
    # If auto-approved, set validation info
    if default_status == ValidationStatus.APPROVED:
        publication.validateur_id = current_user.id
        publication.date_validation = date.today()
        publication.commentaire_validation = "Publication directe - statut chercheur"
    
    db.add(publication)
    db.commit()
    db.refresh(publication)
    
    return publication


@router.put("/{publication_id}", response_model=PublicationResponse)
def edit_publication(
    publication_id: int,
    payload: PublicationUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_publication_validate)
):
    """Modifier une publication - Requiert permission publication.update."""
    return update_publication(db, publication_id, payload)


@router.post("/{publication_id}/validate", response_model=PublicationResponse)
def validate_publication(
    publication_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_publication_validate)
):
    """Valider une publication.
    
    Requiert la permission 'publication.validate'.
    Seuls les administrateurs, directeurs, et responsables d'axe peuvent valider.
    """
    publication = get_publication_by_id(db, publication_id)
    
    # Check if user can validate this specific publication
    if not WorkflowService.can_approve_publication(db, current_user, publication):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de valider cette publication"
        )
    
    # Validate the publication
    success = WorkflowService.validate_content(
        db, current_user, publication, comment
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Échec de la validation"
        )
    
    return publication


@router.post("/{publication_id}/reject", response_model=PublicationResponse)
def reject_publication(
    publication_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_publication_validate)
):
    """Rejeter une publication.
    
    Requiert la permission 'publication.validate'.
    """
    publication = get_publication_by_id(db, publication_id)
    
    # Check if user can reject this publication
    if not WorkflowService.can_approve_publication(db, current_user, publication):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de rejeter cette publication"
        )
    
    # Reject the publication
    success = WorkflowService.reject_content(
        db, current_user, publication, comment
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Échec du rejet"
        )
    
    return publication


@router.delete("/{publication_id}")
def remove_publication(
    publication_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_publication_validate)
):
    """Supprimer une publication - Requiert permission publication.delete."""
    return delete_publication(db, publication_id)
