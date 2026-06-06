"""Workflow Service for handling validation workflows.

This service implements the business logic for content validation:
- Chercheur: direct publication (auto-approved)
- Doctorant: requires validation (pending)
- Responsable d'Axe: can validate content for their axis
- Directeur: can validate content
- Admin: can validate all content
"""
from datetime import date
from typing import Optional

from sqlalchemy.orm import Session

from app.models.enums import ValidationStatus, UserRole
from app.models.user import User
from app.models.publication import Publication
from app.models.projet import Projet
from app.models.dataset import Dataset
from app.models.evenement import Evenement
from app.services.rbac_service import RBACService


class WorkflowService:
    """Service for managing validation workflows."""
    
    @staticmethod
    def get_default_validation_status(user: User) -> ValidationStatus:
        """Get the default validation status based on user role.
        
        According to notes.txt:
        - Chercheur: publication directe (approved)
        - Doctorant: validation obligatoire (pending)
        - Others: pending (requires validation)
        """
        if not user or not user.role:
            return ValidationStatus.PENDING
        
        role_name = user.role.name
        
        if role_name in [UserRole.CHERCHEUR.value, UserRole.ADMIN.value, 
                        UserRole.DIRECTEUR.value, UserRole.RESPONSABLE_AXE.value]:
            # Researchers and admins can publish directly
            return ValidationStatus.APPROVED
        elif role_name == UserRole.DOCTORANT.value:
            # Doctorants require validation
            return ValidationStatus.PENDING
        else:
            # Others (visiteur, partenaire) require validation
            return ValidationStatus.PENDING
    
    @staticmethod
    def can_validate_content(
        session: Session,
        validator: User,
        content_owner_id: Optional[int] = None,
        axe_id: Optional[int] = None
    ) -> bool:
        """Check if a user can validate content.
        
        Validation rules:
        - Admin: can validate all content
        - Directeur: can validate all content
        - Responsable d'Axe: can validate content for their axis
        - Others: cannot validate
        """
        if not validator or not validator.is_active:
            return False
        
        role_name = validator.role.name if validator.role else None
        
        if role_name in [UserRole.ADMIN.value, UserRole.DIRECTEUR.value]:
            return True
        
        if role_name == UserRole.RESPONSABLE_AXE.value:
            # Responsable d'Axe can validate content for their own axis
            # Check if the content belongs to their axis
            if axe_id:
                # Check if this user is responsable for the given axe
                from app.models.responsable_axe import ResponsableAxe
                is_responsable = session.query(ResponsableAxe).filter(
                    ResponsableAxe.chercheur_id == validator.chercheur.id if validator.chercheur else False,
                    ResponsableAxe.axe_id == axe_id
                ).first()
                return is_responsable is not None
            return True  # Allow if no axe_id specified
        
        return False
    
    @staticmethod
    def can_approve_publication(session: Session, validator: User, publication: Publication) -> bool:
        """Check if a user can approve a publication."""
        return WorkflowService.can_validate_content(
            session, validator, publication.axe_id
        )
    
    @staticmethod
    def can_approve_projet(session: Session, validator: User, projet: Projet) -> bool:
        """Check if a user can approve a projet."""
        return WorkflowService.can_validate_content(
            session, validator, None, projet.axe_id
        )
    
    @staticmethod
    def can_approve_dataset(session: Session, validator: User, dataset: Dataset) -> bool:
        """Check if a user can approve a dataset."""
        return WorkflowService.can_validate_content(
            session, validator, None, dataset.axe_id
        )
    
    @staticmethod
    def can_approve_evenement(session: Session, validator: User, evenement: Evenement) -> bool:
        """Check if a user can approve an evenement."""
        return WorkflowService.can_validate_content(
            session, validator, None, evenement.axe_id
        )
    
    @staticmethod
    def validate_content(
        session: Session,
        validator: User,
        content: Publication | Projet | Dataset | Evenement,
        comment: str = ""
    ) -> bool:
        """Validate/approve content if user has permission.
        
        Returns:
            bool: True if validation was successful, False otherwise
        """
        from app.models.publication import Publication
        from app.models.projet import Projet
        from app.models.dataset import Dataset
        from app.models.evenement import Evenement
        
        if not WorkflowService.can_validate_content(session, validator):
            return False
        
        # Get the axe_id based on content type
        axe_id = None
        if isinstance(content, (Publication, Projet, Dataset, Evenement)):
            axe_id = content.axe_id
        
        if not WorkflowService.can_validate_content(session, validator, None, axe_id):
            return False
        
        # Update the content status
        content.statut_validation = ValidationStatus.APPROVED
        content.validateur_id = validator.id
        content.date_validation = date.today()
        content.commentaire_validation = comment
        
        session.commit()
        session.refresh(content)
        
        return True
    
    @staticmethod
    def reject_content(
        session: Session,
        validator: User,
        content: Publication | Projet | Dataset | Evenement,
        comment: str = ""
    ) -> bool:
        """Reject content if user has permission.
        
        Returns:
            bool: True if rejection was successful, False otherwise
        """
        if not WorkflowService.can_validate_content(session, validator):
            return False
        
        # Get the axe_id based on content type
        axe_id = None
        if isinstance(content, (Publication, Projet, Dataset, Evenement)):
            axe_id = content.axe_id
        
        if not WorkflowService.can_validate_content(session, validator, None, axe_id):
            return False
        
        # Update the content status
        content.statut_validation = ValidationStatus.REJECTED
        content.validateur_id = validator.id
        content.date_validation = date.today()
        content.commentaire_validation = comment
        
        session.commit()
        session.refresh(content)
        
        return True
    
    @staticmethod
    def apply_workflow_on_create(
        session: Session,
        creator: User,
        content: Publication | Projet | Dataset | Evenement
    ):
        """Apply workflow rules when content is created.
        
        Sets the default validation status based on creator's role.
        """
        default_status = WorkflowService.get_default_validation_status(creator)
        content.statut_validation = default_status
        
        # If auto-approved, set validation date
        if default_status == ValidationStatus.APPROVED:
            content.date_validation = date.today()
            content.validateur_id = creator.id
            content.commentaire_validation = "Publication directe - statut chercheur"
        
        return content
