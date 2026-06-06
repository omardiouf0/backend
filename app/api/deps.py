"""Dependencies for FastAPI routes.

This module contains dependency functions for:
- Authentication
- Authorization (RBAC)
- Database sessions
"""
from typing import Annotated, Callable

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import get_current_active_user, hash_password, verify_password
from app.db.session import get_db
from app.models.user import User
from app.services.rbac_service import RBACService

# OAuth2 scheme for token authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# ============================================================================
# AUTHENTICATION DEPENDENCIES
# ============================================================================

async def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
) -> User:
    """Get the current authenticated user."""
    return await get_current_active_user(db, token)


async def get_admin_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """Get current user and verify they are an admin."""
    if current_user.role and current_user.role.name != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès réservé aux administrateurs"
        )
    return current_user


async def get_chercheur_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """Get current user and verify they are a chercheur or admin."""
    if current_user.role and current_user.role.name not in ["chercheur", "admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès réservé aux chercheurs"
        )
    return current_user


async def get_directeur_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """Get current user and verify they are a directeur or admin."""
    if current_user.role and current_user.role.name not in ["directeur", "admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès réservé aux directeurs"
        )
    return current_user


async def get_responsable_axe_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """Get current user and verify they are a responsable_axe or admin."""
    if current_user.role and current_user.role.name not in ["responsable_axe", "admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès réservé aux responsables d'axe"
        )
    return current_user


# ============================================================================
# RBAC (Role-Based Access Control) DEPENDENCIES
# ============================================================================

class RequiresPermission:
    """Dependency class to check for specific permissions."""
    
    def __init__(self, permission: str | list[str]):
        """
        Initialize with permission(s) to check.
        
        Args:
            permission: A single permission string or list of permission strings.
                       If a list is provided, the user must have ALL permissions.
        """
        self.permissions = [permission] if isinstance(permission, str) else permission
    
    async def __call__(
        self,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> User:
        """Check if current user has the required permission(s)."""
        for perm in self.permissions:
            if not RBACService.user_has_permission(db, current_user, perm):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"Permission '{perm}' requise"
                )
        return current_user


class RequiresAnyPermission:
    """Dependency class to check for any of the specified permissions."""
    
    def __init__(self, permissions: list[str]):
        """
        Initialize with list of permissions to check.
        
        Args:
            permissions: List of permission strings. User must have AT LEAST ONE.
        """
        self.permissions = permissions
    
    async def __call__(
        self,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user)
    ) -> User:
        """Check if current user has any of the required permissions."""
        if not RBACService.user_has_any_permission(db, current_user, self.permissions):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Une des permissions suivantes est requise: {', '.join(self.permissions)}"
            )
        return current_user


# Convenience dependencies for common permissions
has_publication_create = RequiresPermission("publication.create")
has_publication_read = RequiresPermission("publication.read")
has_publication_update = RequiresPermission("publication.update")
has_publication_delete = RequiresPermission("publication.delete")
has_publication_validate = RequiresPermission("publication.validate")

has_projet_create = RequiresPermission("projet.create")
has_projet_read = RequiresPermission("projet.read")
has_projet_update = RequiresPermission("projet.update")
has_projet_delete = RequiresPermission("projet.delete")
has_projet_validate = RequiresPermission("projet.validate")

has_dataset_create = RequiresPermission("dataset.create")
has_dataset_read = RequiresPermission("dataset.read")
has_dataset_update = RequiresPermission("dataset.update")
has_dataset_delete = RequiresPermission("dataset.delete")
has_dataset_validate = RequiresPermission("dataset.validate")

has_evenement_create = RequiresPermission("evenement.create")
has_evenement_read = RequiresPermission("evenement.read")
has_evenement_update = RequiresPermission("evenement.update")
has_evenement_delete = RequiresPermission("evenement.delete")
has_evenement_validate = RequiresPermission("evenement.validate")

has_axe_manage = RequiresPermission("axe.manage")
has_user_manage = RequiresPermission("user.manage")
has_role_manage = RequiresPermission("role.manage")

has_system_admin = RequiresPermission("system.admin")

# Actualite permissions
has_actualite_create = RequiresPermission("actualite.create")
has_actualite_read = RequiresPermission("actualite.read")
has_actualite_update = RequiresPermission("actualite.update")
has_actualite_delete = RequiresPermission("actualite.delete")
has_actualite_validate = RequiresPermission("actualite.validate")
