"""Permission model for RBAC (Role-Based Access Control)."""
from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Permission(Base):
    """
    Model for system permissions.
    
    Each permission represents a specific action that can be performed
    on a resource (e.g., publication.create, projet.read, user.manage).
    """
    __tablename__ = "permission"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    
    # Resource type (e.g., 'publication', 'projet', 'user')
    resource: Mapped[str | None] = mapped_column(String(50), nullable=True)
    # Action type (e.g., 'create', 'read', 'update', 'delete', 'manage')
    action: Mapped[str | None] = mapped_column(String(50), nullable=True)
    
    # Roles that have this permission (many-to-many through role_permission)
    roles: Mapped[list["Role"]] = relationship(
        "Role",
        secondary="role_permission",
        back_populates="permissions"
    )
