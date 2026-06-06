"""Association table for Role-Permission many-to-many relationship."""
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class RolePermission(Base):
    """
    Association table linking roles to permissions.
    
    This is a many-to-many relationship table.
    """
    __tablename__ = "role_permission"
    
    role_id: Mapped[int] = mapped_column(
        ForeignKey("role.id", ondelete="CASCADE"),
        primary_key=True
    )
    permission_id: Mapped[int] = mapped_column(
        ForeignKey("permission.id", ondelete="CASCADE"),
        primary_key=True
    )
