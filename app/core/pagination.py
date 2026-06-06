"""
Utilitaires de pagination pour les requêtes SQLAlchemy.
"""
from typing import TypeVar, Generic, List
from pydantic import BaseModel

T = TypeVar('T')


class PaginationParams(BaseModel):
    """Paramètres de pagination pour les endpoints."""
    page: int = 1
    limit: int = 10


class PaginatedResponse(BaseModel, Generic[T]):
    """Réponse paginée standard."""
    items: List[T]
    total: int
    page: int
    limit: int
    pages: int

    @classmethod
    def from_query(cls, query, page: int = 1, limit: int = 10):
        """
        Crée une réponse paginée à partir d'une requête SQLAlchemy.
        
        Args:
            query: Requête SQLAlchemy (ex: db.query(User))
            page: Numéro de la page (1-based)
            limit: Nombre d'éléments par page
            
        Returns:
            PaginatedResponse avec les éléments et métadonnées
        """
        # Compter le total
        total = query.count()
        
        # Calculer le nombre de pages
        pages = (total + limit - 1) // limit if total > 0 else 0
        
        # Appliquer offset et limit
        offset = (page - 1) * limit
        items = query.offset(offset).limit(limit).all()
        
        return cls(
            items=items,
            total=total,
            page=page,
            limit=limit,
            pages=pages
        )
