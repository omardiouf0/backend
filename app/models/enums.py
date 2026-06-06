from enum import Enum


class ValidationStatus(str, Enum):
    """Statuts pour le workflow de validation."""
    DRAFT = "draft"        # Brouillon (non soumis)
    PENDING = "pending"    # En attente de validation
    APPROVED = "approved"  # Approuvé
    REJECTED = "rejected"  # Rejeté
    ARCHIVED = "archived"  # Archivé


class DataClassification(str, Enum):
    """Niveaux de classification des données."""
    PUBLIC = "public"      # Accès libre (tout le monde)
    PRIVE = "prive"       # Accès personnel (propriétaire uniquement)
    PROTEGE = "protege"   # Accès restreint (UMMISCO/UNESCO/domaine)


class PublicationType(str, Enum):
    """Types de publications scientifiques."""
    ARTICLE = "article"
    CONFERENCE = "conference"
    CHAPITRE = "chapitre"
    RAPPORT = "rapport"
    THESE = "these"
    MEMOIRE = "memoire"


class ProjetStatut(str, Enum):
    """Statuts des projets."""
    PLANIFIE = "planifie"
    EN_COURS = "en_cours"
    SUSPENDU = "suspendu"
    TERMINE = "termine"


class EvenementType(str, Enum):
    """Types d'événements."""
    CONFERENCE = "conference"
    ATELIER = "atelier"
    SEMINAIRE = "seminaire"
    JOURNEE = "journee"
    LANCEMENT = "lancement"


class PartenaireType(str, Enum):
    """Types de partenaires."""
    UNIVERSITE = "universite"
    INSTITUT = "institut"
    ECOLE = "ecole"
    CENTRE = "centre"
    ENTREPRISE = "entreprise"
    ORGANISATION = "organisation"


class BailleurType(str, Enum):
    """Types de bailleurs."""
    INSTITUT = "institut"
    AGENCE = "agence"
    ORGANISATION = "organisation"
    UNIVERSITE = "universite"
    FONDATION = "fondation"


class UserRole(str, Enum):
    """Rôles des utilisateurs."""
    ADMIN = "admin"
    DIRECTEUR = "directeur"
    RESPONSABLE_AXE = "responsable_axe"
    CHERCHEUR = "chercheur"
    DOCTORANT = "doctorant"
    PARTENAIRE = "partenaire"
    VISITEUR = "visiteur"


class PermissionName(str, Enum):
    """Nom des permissions pour le RBAC."""
    # Publication permissions
    PUBLICATION_CREATE = "publication.create"
    PUBLICATION_READ = "publication.read"
    PUBLICATION_UPDATE = "publication.update"
    PUBLICATION_DELETE = "publication.delete"
    PUBLICATION_VALIDATE = "publication.validate"
    
    # Projet permissions
    PROJET_CREATE = "projet.create"
    PROJET_READ = "projet.read"
    PROJET_UPDATE = "projet.update"
    PROJET_DELETE = "projet.delete"
    PROJET_VALIDATE = "projet.validate"
    
    # Dataset permissions
    DATASET_CREATE = "dataset.create"
    DATASET_READ = "dataset.read"
    DATASET_UPDATE = "dataset.update"
    DATASET_DELETE = "dataset.delete"
    DATASET_VALIDATE = "dataset.validate"
    
    # Evenement permissions
    EVENEMENT_CREATE = "evenement.create"
    EVENEMENT_READ = "evenement.read"
    EVENEMENT_UPDATE = "evenement.update"
    EVENEMENT_DELETE = "evenement.delete"
    EVENEMENT_VALIDATE = "evenement.validate"
    
    # Axe permissions
    AXE_CREATE = "axe.create"
    AXE_READ = "axe.read"
    AXE_UPDATE = "axe.update"
    AXE_DELETE = "axe.delete"
    AXE_MANAGE = "axe.manage"
    
    # User permissions
    USER_CREATE = "user.create"
    USER_READ = "user.read"
    USER_UPDATE = "user.update"
    USER_DELETE = "user.delete"
    USER_MANAGE = "user.manage"
    
    # Role permissions
    ROLE_MANAGE = "role.manage"
    
    # Partenaire permissions
    PARTENAIRE_MANAGE = "partenaire.manage"
    
    # Chercheur permissions
    CHERCHEUR_MANAGE = "chercheur.manage"
    
    # System permissions
    SYSTEM_ADMIN = "system.admin"
    
    # Actualite permissions
    ACTUALITE_CREATE = "actualite.create"
    ACTUALITE_READ = "actualite.read"
    ACTUALITE_UPDATE = "actualite.update"
    ACTUALITE_DELETE = "actualite.delete"
    ACTUALITE_VALIDATE = "actualite.validate"
