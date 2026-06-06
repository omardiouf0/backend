"""Schemas for Permission model."""
from pydantic import BaseModel, ConfigDict


class PermissionBase(BaseModel):
    """Base permission schema."""
    name: str
    description: str | None = None
    resource: str | None = None
    action: str | None = None


class PermissionCreate(PermissionBase):
    """Schema for creating a permission."""
    pass


class PermissionUpdate(BaseModel):
    """Schema for updating a permission."""
    name: str | None = None
    description: str | None = None
    resource: str | None = None
    action: str | None = None


class PermissionResponse(PermissionBase):
    """Schema for permission response."""
    id: int
    
    model_config = ConfigDict(from_attributes=True)
