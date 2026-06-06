"""Audit Service for logging actions in the system."""
from datetime import datetime
from typing import Any

from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog
from app.models.user import User


class AuditService:
    """Service for logging audit events."""
    
    @staticmethod
    def log_action(
        db: Session,
        action: str,
        user: User | None = None,
        resource_type: str | None = None,
        resource_id: int | None = None,
        details: dict | None = None,
        status: str = "success",
        error_message: str | None = None,
        ip_address: str | None = None,
        user_agent: str | None = None
    ) -> AuditLog:
        """
        Log an action to the audit log.
        
        Args:
            db: Database session
            action: Action performed (e.g., "user.login", "publication.create")
            user: The user who performed the action
            resource_type: Type of resource affected (e.g., "Publication", "User")
            resource_id: ID of the resource affected
            details: Additional details as dict
            status: "success" or "failure"
            error_message: Error message if status is "failure"
            ip_address: Client IP address
            user_agent: Client user agent
        
        Returns:
            The created AuditLog record
        """
        log_entry = AuditLog(
            user_id=user.id if user else None,
            user_email=user.email if user else None,
            user_role=user.role.name if user and user.role else None,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            details=details,
            ip_address=ip_address,
            user_agent=user_agent,
            status=status,
            error_message=error_message
        )
        
        db.add(log_entry)
        db.commit()
        db.refresh(log_entry)
        
        return log_entry
    
    @staticmethod
    def log_login(
        db: Session,
        user: User,
        ip_address: str | None = None,
        user_agent: str | None = None
    ) -> AuditLog:
        """Log a user login."""
        return AuditService.log_action(
            db=db,
            action="user.login",
            user=user,
            details={"email": user.email, "role": user.role.name if user.role else None},
            ip_address=ip_address,
            user_agent=user_agent
        )
    
    @staticmethod
    def log_logout(
        db: Session,
        user: User,
        ip_address: str | None = None
    ) -> AuditLog:
        """Log a user logout."""
        return AuditService.log_action(
            db=db,
            action="user.logout",
            user=user,
            ip_address=ip_address
        )
    
    @staticmethod
    def log_create(
        db: Session,
        user: User,
        resource_type: str,
        resource_id: int,
        details: dict | None = None
    ) -> AuditLog:
        """Log resource creation."""
        return AuditService.log_action(
            db=db,
            action=f"{resource_type}.create",
            user=user,
            resource_type=resource_type,
            resource_id=resource_id,
            details=details
        )
    
    @staticmethod
    def log_update(
        db: Session,
        user: User,
        resource_type: str,
        resource_id: int,
        details: dict | None = None
    ) -> AuditLog:
        """Log resource update."""
        return AuditService.log_action(
            db=db,
            action=f"{resource_type}.update",
            user=user,
            resource_type=resource_type,
            resource_id=resource_id,
            details=details
        )
    
    @staticmethod
    def log_delete(
        db: Session,
        user: User,
        resource_type: str,
        resource_id: int,
        details: dict | None = None
    ) -> AuditLog:
        """Log resource deletion."""
        return AuditService.log_action(
            db=db,
            action=f"{resource_type}.delete",
            user=user,
            resource_type=resource_type,
            resource_id=resource_id,
            details=details
        )
    
    @staticmethod
    def log_validate(
        db: Session,
        user: User,
        resource_type: str,
        resource_id: int,
        comment: str | None = None
    ) -> AuditLog:
        """Log validation action."""
        return AuditService.log_action(
            db=db,
            action=f"{resource_type}.validate",
            user=user,
            resource_type=resource_type,
            resource_id=resource_id,
            details={"comment": comment, "new_status": "approved"}
        )
    
    @staticmethod
    def log_reject(
        db: Session,
        user: User,
        resource_type: str,
        resource_id: int,
        comment: str | None = None
    ) -> AuditLog:
        """Log rejection action."""
        return AuditService.log_action(
            db=db,
            action=f"{resource_type}.reject",
            user=user,
            resource_type=resource_type,
            resource_id=resource_id,
            details={"comment": comment, "new_status": "rejected"}
        )
