# Import all models to ensure relationships work correctly
from app.models.actualite import Actualite
from app.models.audit_log import AuditLog
from app.models.affiliation import Affiliation
from app.models.axe import Axe
from app.models.bailleur import Bailleur
from app.models.chercheur import Chercheur
from app.models.dataset import Dataset
from app.models.directeur import Directeur
from app.models.enums import (
    BailleurType,
    DataClassification,
    EvenementType,
    PartenaireType,
    PermissionName,
    ProjetStatut,
    PublicationType,
    UserRole,
    ValidationStatus,
)
from app.models.evenement import Evenement
from app.models.financer import Financer
from app.models.inscription import Inscription
from app.models.partenaire import Partenaire
from app.models.partenariat_projet import PartenariatProjet
from app.models.participer_projet import ParticiperProjet
from app.models.permission import Permission
from app.models.projet import Projet
from app.models.publication import Publication
from app.models.publication_dataset import PublicationDataset
from app.models.rediger import Rediger
from app.models.responsable_axe import ResponsableAxe
from app.models.role import Role
from app.models.role_permission import RolePermission
from app.models.simulation import Simulation
from app.models.supervision import Supervision
from app.models.telechargement import Telechargement
from app.models.user import User
