"""Routes API pour consulter les logs d'audit.

Ces endpoints permettent aux administrateurs de consulter l'historique
des actions effectuées dans le système.
"""
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_db
from app.core.pagination import PaginatedResponse, PaginationParams
from app.models.audit_log import AuditLog
from app.models.user import User
from app.schemas.audit_log import AuditLogResponse, AuditLogFilter

router = APIRouter(prefix="/audit-logs", tags=["audit_logs"])


@router.get("/", response_model=PaginatedResponse[AuditLogResponse])
def read_audit_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
    pagination: PaginationParams = Depends(),
    action: str | None = Query(None, description="Filtrer par type d'action"),
    resource_type: str | None = Query(None, description="Filtrer par type de ressource"),
    user_id: int | None = Query(None, description="Filtrer par ID utilisateur"),
    start_date: datetime | None = Query(None, description="Filtrer par date de début"),
    end_date: datetime | None = Query(None, description="Filtrer par date de fin"),
    status: str | None = Query(None, description="Filtrer par statut (success/failure)")
):
    """Lister tous les logs d'audit avec filtres et pagination.
    
    Accessible uniquement aux administrateurs.
    """
    query = db.query(AuditLog)
    
    # Appliquer les filtres
    if action:
        query = query.filter(AuditLog.action.ilike(f"%{action}%"))
    
    if resource_type:
        query = query.filter(AuditLog.resource_type.ilike(f"%{resource_type}%"))
    
    if user_id:
        query = query.filter(AuditLog.user_id == user_id)
    
    if start_date:
        query = query.filter(AuditLog.timestamp >= start_date)
    
    if end_date:
        query = query.filter(AuditLog.timestamp <= end_date)
    
    if status:
        query = query.filter(AuditLog.status == status)
    
    # Ordonner par date décroissante
    query = query.order_by(AuditLog.timestamp.desc())
    
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/{log_id}", response_model=AuditLogResponse)
def read_audit_log(
    log_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)
):
    """Lire un log d'audit spécifique."""
    audit_log = db.query(AuditLog).filter(AuditLog.id == log_id).first()
    if not audit_log:
        raise HTTPException(status_code=404, detail="Log d'audit non trouvé")
    return audit_log


@router.get("/user/{user_id}", response_model=PaginatedResponse[AuditLogResponse])
def read_audit_logs_by_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
    pagination: PaginationParams = Depends()
):
    """Lister les logs d'audit pour un utilisateur spécifique."""
    query = db.query(AuditLog).filter(AuditLog.user_id == user_id)
    query = query.order_by(AuditLog.timestamp.desc())
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/resource/{resource_type}", response_model=PaginatedResponse[AuditLogResponse])
def read_audit_logs_by_resource(
    resource_type: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
    pagination: PaginationParams = Depends()
):
    """Lister les logs d'audit pour un type de ressource spécifique."""
    query = db.query(AuditLog).filter(AuditLog.resource_type == resource_type)
    query = query.order_by(AuditLog.timestamp.desc())
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)
