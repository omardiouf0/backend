"""Routes API pour la gestion des Actualités."""
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, has_actualite_create, has_actualite_validate
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.actualite import Actualite
from app.models.user import User
from app.models.enums import ValidationStatus
from app.schemas.actualite import ActualiteCreate, ActualiteResponse, ActualiteUpdate
from app.services.workflow_service import WorkflowService

router = APIRouter(prefix="/actualites", tags=["actualites"])


@router.get("/", response_model=PaginatedResponse[ActualiteResponse])
def read_actualites(
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Lister toutes les actualités avec pagination."""
    query = db.query(Actualite)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{actualite_id}", response_model=ActualiteResponse)
def read_actualite(actualite_id: int, db: Session = Depends(get_db)):
    """Lire une actualité spécifique."""
    actualite = db.query(Actualite).filter(Actualite.id == actualite_id).first()
    if not actualite:
        raise HTTPException(status_code=404, detail="Actualité non trouvée")
    return actualite


@router.post("/", response_model=ActualiteResponse)
def create_actualite(
    payload: ActualiteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_actualite_create)
):
    """Créer une actualité.
    
    Workflow:
    - Chercheur/Admin/Directeur/Responsable: publication directe (APPROVED)
    - Doctorant/Partenaire/Visiteur: validation obligatoire (PENDING)
    """
    # Create the actualite with default values from payload
    actualite_dict = payload.model_dump()
    actualite = Actualite(**actualite_dict)
    
    # Set author
    actualite.auteur_id = current_user.id
    
    # Apply workflow based on user role
    default_status = WorkflowService.get_default_validation_status(current_user)
    actualite.statut_validation = default_status
    
    # If auto-approved, set validation info
    if default_status == ValidationStatus.APPROVED:
        actualite.validateur_id = current_user.id
        actualite.date_validation = date.today()
        actualite.commentaire_validation = "Publication directe - statut chercheur"
    
    db.add(actualite)
    db.commit()
    db.refresh(actualite)
    
    return actualite


@router.put("/{actualite_id}", response_model=ActualiteResponse)
def update_actualite(
    actualite_id: int,
    payload: ActualiteUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_actualite_validate)
):
    """Mettre à jour une actualité."""
    actualite = db.query(Actualite).filter(Actualite.id == actualite_id).first()
    if not actualite:
        raise HTTPException(status_code=404, detail="Actualité non trouvée")
    
    # Update fields
    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(actualite, field, value)
    
    actualite.date_mise_a_jour = date.today()
    
    db.commit()
    db.refresh(actualite)
    
    return actualite


@router.post("/{actualite_id}/validate", response_model=ActualiteResponse)
def validate_actualite(
    actualite_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_actualite_validate)
):
    """Valider une actualité."""
    actualite = db.query(Actualite).filter(Actualite.id == actualite_id).first()
    if not actualite:
        raise HTTPException(status_code=404, detail="Actualité non trouvée")
    
    # Apply workflow validation
    success = WorkflowService.validate_content(db, current_user, actualite, comment)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de valider cette actualité"
        )
    
    # Refresh to get updated values
    db.refresh(actualite)
    return actualite


@router.post("/{actualite_id}/reject", response_model=ActualiteResponse)
def reject_actualite(
    actualite_id: int,
    comment: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(has_actualite_validate)
):
    """Rejeter une actualité."""
    actualite = db.query(Actualite).filter(Actualite.id == actualite_id).first()
    if not actualite:
        raise HTTPException(status_code=404, detail="Actualité non trouvée")
    
    # Apply workflow rejection
    success = WorkflowService.reject_content(db, current_user, actualite, comment)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas la permission de rejeter cette actualité"
        )
    
    # Refresh to get updated values
    db.refresh(actualite)
    return actualite


@router.delete("/{actualite_id}")
def delete_actualite(
    actualite_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(has_actualite_validate)
):
    """Supprimer une actualité."""
    actualite = db.query(Actualite).filter(Actualite.id == actualite_id).first()
    if not actualite:
        raise HTTPException(status_code=404, detail="Actualité non trouvée")
    
    db.delete(actualite)
    db.commit()
    
    return {"message": "Actualité supprimée avec succès"}
