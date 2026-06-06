"""
Endpoints de recherche pour le backend UMMISCO.
Permet de rechercher dans différentes entités avec des filtres.
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy import or_, and_, select
from sqlalchemy.orm import Session, joinedload

from app.api.deps import get_current_user
from app.core.pagination import PaginatedResponse, PaginationParams
from app.db.session import get_db
from app.models.axe import Axe
from app.models.chercheur import Chercheur
from app.models.publication import Publication
from app.models.projet import Projet
from app.models.user import User
from app.models.dataset import Dataset
from app.schemas.axe import AxeResponse
from app.schemas.chercheur import ChercheurResponse
from app.schemas.publication import PublicationResponse
from app.schemas.projet import ProjetResponse
from app.schemas.dataset import DatasetResponse
from app.schemas.user import UserResponse

router = APIRouter(prefix="/search", tags=["search"])


# ===========================================
# Recherche globale
# ===========================================

@router.get("/global/", tags=["search"])
def global_search(
    query: str = Query(..., min_length=1, description="Terme de recherche"),
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """
    Recherche globale dans toutes les entités.
    
    Recherche dans : chercheurs, publications, projets, axes, datasets
    """
    from app.schemas.chercheur import ChercheurResponse
    
    # Recherche dans les chercheurs
    chercheur_query = db.query(Chercheur).filter(
        or_(
            Chercheur.nom_complet.ilike(f"%{query}%"),
            Chercheur.titre.ilike(f"%{query}%"),
            Chercheur.institution.ilike(f"%{query}%")
        )
    )
    chercheurs = PaginatedResponse.from_query(
        chercheur_query, pagination.page, pagination.limit
    )
    
    return {
        "chercheurs": chercheurs,
        "message": f"Recherche globale pour : {query}"
    }


# ===========================================
# Recherche par entité
# ===========================================

@router.get("/chercheurs/", response_model=PaginatedResponse[ChercheurResponse])
def search_chercheurs(
    nom: str = Query(None, description="Filtrer par nom"),
    institution: str = Query(None, description="Filtrer par institution"),
    axe_id: int = Query(None, description="Filtrer par axe"),
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Rechercher des chercheurs avec filtres."""
    from app.models.affiliation import Affiliation
    
    query = db.query(Chercheur)
    
    # Appliquer les filtres
    if nom:
        query = query.filter(Chercheur.nom_complet.ilike(f"%{nom}%"))
    if institution:
        query = query.filter(Chercheur.institution.ilike(f"%{institution}%"))
    if axe_id:
        # Filtrer par affiliation avec un axe
        chercheur_ids = db.query(Affiliation.chercheur_id).filter(
            Affiliation.axe_id == axe_id
        ).subquery()
        query = query.filter(Chercheur.id.in_(chercheur_ids))
    
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/publications/", response_model=PaginatedResponse[PublicationResponse])
def search_publications(
    titre: str = Query(None, description="Filtrer par titre"),
    annee: int = Query(None, description="Filtrer par année"),
    axe_id: int = Query(None, description="Filtrer par axe"),
    type: str = Query(None, description="Filtrer par type"),
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Rechercher des publications avec filtres."""
    query = db.query(Publication)
    
    if titre:
        query = query.filter(Publication.titre.ilike(f"%{titre}%"))
    if annee:
        query = query.filter(Publication.annee == annee)
    if axe_id:
        query = query.filter(Publication.axe_id == axe_id)
    if type:
        query = query.filter(Publication.type.ilike(f"%{type}%"))
    
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/axes/", response_model=PaginatedResponse[AxeResponse])
def search_axes(
    nom: str = Query(None, description="Filtrer par nom"),
    thematique: str = Query(None, description="Filtrer par thématique (portail)"),
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Rechercher des axes (portails thématiques) avec filtres."""
    query = db.query(Axe)
    
    if nom:
        query = query.filter(Axe.nom.ilike(f"%{nom}%"))
    if thematique:
        query = query.filter(Axe.thematique.ilike(f"%{thematique}%"))
    
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/projets/", response_model=PaginatedResponse[ProjetResponse])
def search_projets(
    titre: str = Query(None, description="Filtrer par titre"),
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Rechercher des projets avec filtres."""
    query = db.query(Projet)
    
    if titre:
        query = query.filter(Projet.titre.ilike(f"%{titre}%"))
    
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)


@router.get("/datasets/", response_model=PaginatedResponse[DatasetResponse])
def search_datasets(
    titre: str = Query(None, description="Filtrer par titre"),
    db: Session = Depends(get_db),
    pagination: PaginationParams = Depends()
):
    """Rechercher des datasets avec filtres."""
    query = db.query(Dataset)
    
    if titre:
        query = query.filter(Dataset.titre.ilike(f"%{titre}%"))
    
    return PaginatedResponse.from_query(query, pagination.page, pagination.limit)
