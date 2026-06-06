from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.user import User
from app.repository.user_repository import (
    create_user,
    delete_user,
    get_user_by_id,
    get_users,
    update_user,
)
from app.schemas.user import UserCreate, UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=PaginatedResponse[UserResponse])
def read_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),  # Seuls les admins peuvent lister tous les users
    pagination: PaginationParams = Depends()
):
    """Lister tous les utilisateurs avec pagination - Réservé aux admins."""
    from sqlalchemy import select
    query = db.query(User)
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)

@router.get("/{user_id}", response_model=UserResponse)
def read_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  # Tout user peut voir un profil
):
    return get_user_by_id(db, user_id)

@router.post("/", response_model=UserResponse)
def add_user(
    payload: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)  # Seuls les admins peuvent créer des users
):
    return create_user(db, payload)

@router.put("/{user_id}", response_model=UserResponse)
def edit_user(
    user_id: int,
    payload: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)  # Seuls les admins peuvent modifier un user
):
    return update_user(db, user_id, payload)

@router.delete("/{user_id}")
def remove_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user)  # Seuls les admins peuvent supprimer un user
):
    return delete_user(db, user_id)
