"""Audit Log model for security and tracking."""
from datetime import datetime
from typing import Optional
from sqlalchemy import String, Text, DateTime, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class AuditLog(Base):
    """
    Model for audit logging.
    
    Tracks all important actions in the system for security and debugging:
    - User logins
    - Content creation/updates/deletions
    - Validation actions
    - Permission changes
    """
    __tablename__ = "audit_log"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    
    # Who performed the action
    user_id: Mapped[Optional[int]] = mapped_column(nullable=True, index=True)
    user_email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    user_role: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    
    # What action was performed
    action: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    
    # On what resource
    resource_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True, index=True)
    resource_id: Mapped[Optional[int]] = mapped_column(nullable=True, index=True)
    
    # Details of the action
    details: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    
    # IP address and user agent
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    user_agent: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Timestamp
    timestamp: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.utcnow
    )
    
    # Status (success/failure)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="success", index=True)
    
    # Error message if failed
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
