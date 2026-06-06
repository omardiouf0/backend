"""Role model for RBAC (Role-Based Access Control)."""
from sqlalchemy import Boolean, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class Role(Base):
    """
    Model for user roles.
    
    Roles define collections of permissions. Each user has one role,
    and each role has multiple permissions.
    
    Default roles:
    - visiteur: Read-only access to public data
    - doctorant: Can create content but requires validation
    - chercheur: Can publish directly, manage own content
    - responsable_axe: Can validate content for their axis
    - directeur: Supervision scientifique, manage axes
    - admin: Full access to everything
    """
    __tablename__ = "role"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_default: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Users with this role
    users: Mapped[list["User"]] = relationship(
        "User",
        back_populates="role"
    )
    
    # Permissions granted to this role
    permissions: Mapped[list["Permission"]] = relationship(
        "Permission",
        secondary="role_permission",
        back_populates="roles"
    )
