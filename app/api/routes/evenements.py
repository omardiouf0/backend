from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date

from app.api.deps import get_current_user, has_evenement_create, has_evenement_validate
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.evenement import Evenement
from app.models.enums import ValidationStatus
from app.repository.evenement_repository import (
    create_evenement,
    delete_evenement,
    get_evenement_by_id,
    get_evenements,
    update_evenement,
)
from app.schemas.evenement import EvenementCreate, EvenementResponse, EvenementUpdate
from app.services.workflow_service import WorkflowService
from app.services.rbac_service import RBACService

router = APIRouter(prefix="/evenements", tags=["evenements"])


@router.get("/", response_model=PaginatedResponse[EvenementResponse])
def read_evenements(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les événements - Accès public avec pagination."""
    query = db.query(Evenement)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{evenement_id}", response_model=EvenementResponse)
def read_evenement(evenement_id: int, db: Session = Depends(get_db)):
    """Voir un événement - Accès public."""
    return get_evenement_by_id(db, evenement_id)


@router.post("/", response_model=EvenementResponse)
def add_evenement(
    payload: EvenementCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_evenement_create)
):
    """Créer un événement.
    
    Workflow:
    - Chercheur/Admin/Directeur/Responsable: évènement direct (APPROVED)
    - Doctorant/Partenaire/Visiteur: validation obligatoire (PENDING)
    """
    # Create the evenement with default values from payload
    evenement_dict = payload.model_dump()
    
    # Apply workflow based on user role
    evenement = Evenement(**evenement_dict)
    
    # Set workflow status based on user role
    default_status = WorkflowService.get_default_validation_status(current_user)
    evenement.statut_validation = default_status
    
    # If auto-approved, set validation info
    if default_status == ValidationStatus.APPROVED:
        evenement.validateur_id = current_user.id
        evenement.date_validation = date.today()
        evenement.commentaire_validation = "Événement direct - statut chercheur"
    
    db.add(evenement)
    db.commit()
    db.refresh(evenement)
    
    return evenement


@router.post("/{evenement_id}/validate", response_model=EvenementResponse)
def validate_evenement(
    evenement_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_evenement_validate)
):
    """Valider un événement.
    
    Requiert la permission 'evenement.validate'.
    """
    evenement = get_evenement_by_id(db, evenement_id)
    
    # Check if user can validate this evenement
    if not WorkflowService.can_approve_evenement(db, current_user, evenement):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de valider cet événement"
        )
    
    # Validate the evenement
    success = WorkflowService.validate_content(
        db, current_user, evenement, comment
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Échec de la validation"
        )
    
    return evenement


@router.post("/{evenement_id}/reject", response_model=EvenementResponse)
def reject_evenement(
    evenement_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_evenement_validate)
):
    """Rejeter un événement.
    
    Requiert la permission 'evenement.validate'.
    """
    evenement = get_evenement_by_id(db, evenement_id)
    
    # Check if user can reject this evenement
    if not WorkflowService.can_approve_evenement(db, current_user, evenement):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de rejeter cet événement"
        )
    
    # Reject the evenement
    success = WorkflowService.reject_content(
        db, current_user, evenement, comment
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Échec du rejet"
        )
    
    return evenement


@router.put("/{evenement_id}", response_model=EvenementResponse)
def edit_evenement(
    evenement_id: int,
    payload: EvenementUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_evenement_validate)
):
    """Modifier un événement - Requiert permission evenement.update."""
    return update_evenement(db, evenement_id, payload)


@router.delete("/{evenement_id}")
def remove_evenement(
    evenement_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_evenement_validate)
):
    """Supprimer un événement - Requiert permission evenement.delete."""
    return delete_evenement(db, evenement_id)
