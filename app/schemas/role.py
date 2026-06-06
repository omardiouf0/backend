"""Schemas for Role model."""
from pydantic import BaseModel, ConfigDict


class RoleBase(BaseModel):
    """Base role schema."""
    name: str
    description: str | None = None
    is_default: bool = False


class RoleCreate(RoleBase):
    """Schema for creating a role."""
    pass


class RoleUpdate(BaseModel):
    """Schema for updating a role."""
    name: str | None = None
    description: str | None = None
    is_default: bool | None = None


class RoleResponse(RoleBase):
    """Schema for role response."""
    id: int
    
    model_config = ConfigDict(from_attributes=True)


class RoleWithPermissionsResponse(RoleResponse):
    """Schema for role response with permissions."""
    permissions: list["PermissionResponse"] = []
    
    model_config = ConfigDict(from_attributes=True)
