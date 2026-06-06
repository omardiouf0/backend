from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date

from app.api.deps import get_current_user, has_projet_create, has_projet_validate
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.models.projet import Projet
from app.models.enums import ValidationStatus
from app.repository.projet_repository import (
    create_projet,
    delete_projet,
    get_projet_by_id,
    get_projets,
    update_projet,
)
from app.schemas.projet import ProjetCreate, ProjetResponse, ProjetUpdate
from app.services.workflow_service import WorkflowService
from app.services.rbac_service import RBACService

router = APIRouter(prefix="/projets", tags=["projets"])


@router.get("/", response_model=PaginatedResponse[ProjetResponse])
def read_projets(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister tous les projets avec pagination."""
    query = db.query(Projet)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{projet_id}", response_model=ProjetResponse)
def read_projet(projet_id: int, db: Session = Depends(get_db)):
    return get_projet_by_id(db, projet_id)


@router.post("/", response_model=ProjetResponse)
def add_projet(
    payload: ProjetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_projet_create)
):
    """Créer un projet.
    
    Workflow:
    - Chercheur/Admin/Directeur/Responsable: projet direct (APPROVED)
    - Doctorant/Partenaire/Visiteur: validation obligatoire (PENDING)
    """
    # Create the projet with default values from payload
    projet_dict = payload.model_dump()
    
    # Apply workflow based on user role
    projet = Projet(**projet_dict)
    
    # Set workflow status based on user role
    default_status = WorkflowService.get_default_validation_status(current_user)
    projet.statut_validation = default_status
    
    # If auto-approved, set validation info
    if default_status == ValidationStatus.APPROVED:
        projet.validateur_id = current_user.id
        projet.date_validation = date.today()
        projet.commentaire_validation = "Projet direct - statut chercheur"
    
    db.add(projet)
    db.commit()
    db.refresh(projet)
    
    return projet


@router.post("/{projet_id}/validate", response_model=ProjetResponse)
def validate_projet(
    projet_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_projet_validate)
):
    """Valider un projet.
    
    Requiert la permission 'projet.validate'.
    """
    projet = get_projet_by_id(db, projet_id)
    
    # Check if user can validate this projet
    if not WorkflowService.can_approve_projet(db, current_user, projet):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de valider ce projet"
        )
    
    # Validate the projet
    success = WorkflowService.validate_content(
        db, current_user, projet, comment
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Échec de la validation"
        )
    
    return projet


@router.post("/{projet_id}/reject", response_model=ProjetResponse)
def reject_projet(
    projet_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_projet_validate)
):
    """Rejeter un projet.
    
    Requiert la permission 'projet.validate'.
    """
    projet = get_projet_by_id(db, projet_id)
    
    # Check if user can reject this projet
    if not WorkflowService.can_approve_projet(db, current_user, projet):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de rejeter ce projet"
        )
    
    # Reject the projet
    success = WorkflowService.reject_content(
        db, current_user, projet, comment
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Échec du rejet"
        )
    
    return projet


@router.put("/{projet_id}", response_model=ProjetResponse)
def edit_projet(
    projet_id: int,
    payload: ProjetUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_projet_validate)
):
    """Modifier un projet - Requiert permission projet.update."""
    return update_projet(db, projet_id, payload)


@router.delete("/{projet_id}")
def remove_projet(
    projet_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_projet_validate)
):
    """Supprimer un projet - Requiert permission projet.delete."""
    return delete_projet(db, projet_id)
