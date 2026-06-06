"""Schemas Pydantic pour les logs d'audit."""
from datetime import datetime
from typing import Any
from pydantic import BaseModel, ConfigDict


class AuditLogBase(BaseModel):
    """Base schema pour les logs d'audit."""
    action: str
    resource_type: str | None = None
    resource_id: int | None = None
    details: dict[str, Any] | None = None
    status: str = "success"
    error_message: str | None = None


class AuditLogCreate(AuditLogBase):
    """Schema pour créer un log d'audit."""
    user_id: int | None = None
    user_email: str | None = None
    user_role: str | None = None
    ip_address: str | None = None
    user_agent: str | None = None


class AuditLogResponse(AuditLogBase):
    """Schema pour la réponse d'un log d'audit (lecture)."""
    id: int
    user_id: int | None = None
    user_email: str | None = None
    user_role: str | None = None
    ip_address: str | None = None
    user_agent: str | None = None
    timestamp: datetime
    
    model_config = ConfigDict(from_attributes=True)


class AuditLogFilter(BaseModel):
    """Schema pour filtrer les logs d'audit."""
    user_id: int | None = None
    user_email: str | None = None
    action: str | None = None
    resource_type: str | None = None
    status: str | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    page: int = 1
    page_size: int = 50
