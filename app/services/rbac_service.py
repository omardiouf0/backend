"""RBAC (Role-Based Access Control) Service.

This service provides functionality for checking user permissions.
"""
from functools import lru_cache
from typing import Optional

from sqlalchemy.orm import Session

from app.models.user import User
from app.models.role import Role
from app.models.permission import Permission


class RBACService:
    """Service for managing RBAC operations."""
    
    @staticmethod
    @lru_cache(maxsize=1000)
    def get_permission_by_name(session: Session, permission_name: str) -> Optional[Permission]:
        """Get a permission by its name (cached)."""
        return session.query(Permission).filter(Permission.name == permission_name).first()
    
    @staticmethod
    def user_has_permission(
        session: Session, 
        user: User, 
        permission_name: str
    ) -> bool:
        """Check if a user has a specific permission."""
        if not user or not user.is_active:
            return False
        
        # Admins have all permissions
        if user.role and user.role.name == "admin":
            return True
        
        # Get the permission
        permission = session.query(Permission).filter(
            Permission.name == permission_name
        ).first()
        
        if not permission:
            return False
        
        # Check if user's role has this permission
        if user.role:
            return permission in user.role.permissions
        
        return False
    
    @staticmethod
    def user_has_any_permission(
        session: Session, 
        user: User, 
        permission_names: list[str]
    ) -> bool:
        """Check if a user has any of the specified permissions."""
        for permission_name in permission_names:
            if RBACService.user_has_permission(session, user, permission_name):
                return True
        return False
    
    @staticmethod
    def user_has_all_permissions(
        session: Session, 
        user: User, 
        permission_names: list[str]
    ) -> bool:
        """Check if a user has all of the specified permissions."""
        for permission_name in permission_names:
            if not RBACService.user_has_permission(session, user, permission_name):
                return False
        return True
    
    @staticmethod
    def get_user_role(user: User) -> Optional[Role]:
        """Get the user's role."""
        return user.role if user else None
    
    @staticmethod
    def get_user_permissions(session: Session, user: User) -> list[Permission]:
        """Get all permissions for a user."""
        if user and user.role:
            return user.role.permissions
        return []
    
    @staticmethod
    def get_permissions_by_resource(session: Session, resource: str) -> list[Permission]:
        """Get all permissions for a specific resource."""
        return session.query(Permission).filter(
            Permission.resource == resource
        ).all()
    
    @staticmethod
    def create_permission(
        session: Session,
        name: str,
        description: str | None = None,
        resource: str | None = None,
        action: str | None = None
    ) -> Permission:
        """Create a new permission."""
        permission = Permission(
            name=name,
            description=description,
            resource=resource,
            action=action
        )
        session.add(permission)
        session.commit()
        session.refresh(permission)
        # Clear cache
        RBACService.get_permission_by_name.cache_clear()
        return permission
    
    @staticmethod
    def assign_permission_to_role(
        session: Session,
        role_name: str,
        permission_name: str
    ) -> bool:
        """Assign a permission to a role."""
        role = session.query(Role).filter(Role.name == role_name).first()
        permission = session.query(Permission).filter(
            Permission.name == permission_name
        ).first()
        
        if role and permission and permission not in role.permissions:
            role.permissions.append(permission)
            session.commit()
            return True
        return False
    
    @staticmethod
    def remove_permission_from_role(
        session: Session,
        role_name: str,
        permission_name: str
    ) -> bool:
        """Remove a permission from a role."""
        role = session.query(Role).filter(Role.name == role_name).first()
        permission = session.query(Permission).filter(
            Permission.name == permission_name
        ).first()
        
        if role and permission and permission in role.permissions:
            role.permissions.remove(permission)
            session.commit()
            return True
        return False
