# UMMISCO Backend Schemas
# Export all schemas for easier importing

from app.schemas.actualite import ActualiteBase, ActualiteCreate, ActualiteUpdate, ActualiteResponse
from app.schemas.audit_log import AuditLogBase, AuditLogCreate, AuditLogResponse, AuditLogFilter
from app.schemas.affiliation import AffiliationResponse, AffiliationCreate, AffiliationUpdate
from app.schemas.axe import AxeBase, AxeCreate, AxeUpdate, AxeResponse, AxeDetailResponse
from app.schemas.bailleur import BailleurBase, BailleurCreate, BailleurUpdate, BailleurResponse
from app.schemas.chercheur import ChercheurBase, ChercheurCreate, ChercheurUpdate, ChercheurResponse
from app.schemas.dataset import DatasetBase, DatasetCreate, DatasetUpdate, DatasetResponse
from app.schemas.directeur import DirecteurBase, DirecteurCreate, DirecteurUpdate, DirecteurResponse
from app.schemas.evenement import EvenementBase, EvenementCreate, EvenementUpdate, EvenementResponse
from app.schemas.financer import FinancerResponse, FinancerCreate, FinancerUpdate
from app.schemas.inscription import InscriptionResponse, InscriptionCreate, InscriptionUpdate
from app.schemas.partenaire import PartenaireBase, PartenaireCreate, PartenaireUpdate, PartenaireResponse
from app.schemas.partenariat_projet import PartenariatProjetResponse, PartenariatProjetCreate, PartenariatProjetUpdate
from app.schemas.participer_projet import ParticiperProjetResponse, ParticiperProjetCreate, ParticiperProjetUpdate
from app.schemas.permission import PermissionBase, PermissionCreate, PermissionUpdate, PermissionResponse
from app.schemas.projet import ProjetBase, ProjetCreate, ProjetUpdate, ProjetResponse
from app.schemas.publication import PublicationBase, PublicationCreate, PublicationUpdate, PublicationResponse
from app.schemas.publication_dataset import PublicationDatasetResponse, PublicationDatasetCreate
from app.schemas.rediger import RedigerResponse, RedigerCreate
from app.schemas.responsable_axe import ResponsableAxeResponse, ResponsableAxeCreate, ResponsableAxeUpdate
from app.schemas.role import RoleBase, RoleCreate, RoleUpdate, RoleResponse, RoleWithPermissionsResponse
from app.schemas.simulation import SimulationResponse, SimulationCreate, SimulationUpdate
from app.schemas.supervision import SupervisionResponse, SupervisionCreate
from app.schemas.telechargement import TelechargementResponse, TelechargementCreate
from app.schemas.user import UserBase, UserCreate, UserUpdate, UserResponse
from app.schemas.auth import LoginRequest, LoginResponse

__all__ = [
    # Actualite
    "ActualiteBase", "ActualiteCreate", "ActualiteUpdate", "ActualiteResponse",
    # AuditLog
    "AuditLogBase", "AuditLogCreate", "AuditLogResponse", "AuditLogFilter",
    # Affiliation
    "AffiliationResponse", "AffiliationCreate", "AffiliationUpdate",
    # Axe
    "AxeBase", "AxeCreate", "AxeUpdate", "AxeResponse", "AxeDetailResponse",
    # Bailleur
    "BailleurBase", "BailleurCreate", "BailleurUpdate", "BailleurResponse",
    # Chercheur
    "ChercheurBase", "ChercheurCreate", "ChercheurUpdate", "ChercheurResponse",
    # Dataset
    "DatasetBase", "DatasetCreate", "DatasetUpdate", "DatasetResponse",
    # Directeur
    "DirecteurBase", "DirecteurCreate", "DirecteurUpdate", "DirecteurResponse",
    # Evenement
    "EvenementBase", "EvenementCreate", "EvenementUpdate", "EvenementResponse",
    # Financer
    "FinancerResponse", "FinancerCreate", "FinancerUpdate",
    # Inscription
    "InscriptionResponse", "InscriptionCreate", "InscriptionUpdate",
    # Partenaire
    "PartenaireBase", "PartenaireCreate", "PartenaireUpdate", "PartenaireResponse",
    # PartenariatProjet
    "PartenariatProjetResponse", "PartenariatProjetCreate", "PartenariatProjetUpdate",
    # ParticiperProjet
    "ParticiperProjetResponse", "ParticiperProjetCreate", "ParticiperProjetUpdate",
    # Permission
    "PermissionBase", "PermissionCreate", "PermissionUpdate", "PermissionResponse",
    # Projet
    "ProjetBase", "ProjetCreate", "ProjetUpdate", "ProjetResponse",
    # Publication
    "PublicationBase", "PublicationCreate", "PublicationUpdate", "PublicationResponse",
    # PublicationDataset
    "PublicationDatasetResponse", "PublicationDatasetCreate",
    # Rediger
    "RedigerResponse", "RedigerCreate",
    # ResponsableAxe
    "ResponsableAxeResponse", "ResponsableAxeCreate", "ResponsableAxeUpdate",
    # Role
    "RoleBase", "RoleCreate", "RoleUpdate", "RoleResponse", "RoleWithPermissionsResponse",
    # Simulation
    "SimulationResponse", "SimulationCreate", "SimulationUpdate",
    # Supervision
    "SupervisionResponse", "SupervisionCreate",
    # Telechargement
    "TelechargementResponse", "TelechargementCreate",
    # User
    "UserBase", "UserCreate", "UserUpdate", "UserResponse",
    # Auth
    "LoginRequest", "LoginResponse",
]
