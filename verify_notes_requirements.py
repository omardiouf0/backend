"""
Verification script for NOTES.TXT requirements.
This script checks all the requirements from NOTES.TXT.
"""
import sys
from pathlib import Path

# Set console encoding to UTF-8 for special characters
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print('='*70)
print('VERIFICATION DES EXIGENCES NOTES.TXT')
print('='*70)

# Track results
results = []

def check(description, status, details=""):
    """Add a check result."""
    results.append({
        'description': description,
        'status': status,  # 'OK', 'FAIL', 'WARN', 'MISSING'
        'details': details
    })
    symbol = {'OK': '✓', 'FAIL': '✗', 'WARN': '⚠', 'MISSING': '-'}[status]
    print(f'{symbol} {status:8} | {description}')
    if details:
        print(f'           | {details}')

# ============================================================================
# Etape 5 - Authentification et Autorisations
# ============================================================================
print('\n' + '='*70)
print('ETAPE 5: AUTHENTIFICATION ET AUTORISATIONS')
print('='*70)

try:
    from app.models.user import User
    from app.models.role import Role
    from app.models.permission import Permission
    from app.models.role_permission import RolePermission
    check("Modèles RBAC existent", "OK")
except ImportError as e:
    check("Modèles RBAC existent", "FAIL", str(e))

try:
    from app.services.rbac_service import RBACService
    check("Service RBAC existe", "OK")
except ImportError as e:
    check("Service RBAC existe", "FAIL", str(e))

try:
    from app.api.deps import (
        RequiresPermission, RequiresAnyPermission,
        has_publication_create, has_projet_create, has_dataset_create, has_evenement_create,
        has_publication_validate, has_projet_validate, has_dataset_validate, has_evenement_validate,
        has_system_admin, has_user_manage, has_role_manage
    )
    check("Dépendances RBAC existent", "OK")
except ImportError as e:
    check("Dépendances RBAC existent", "FAIL", str(e))

try:
    from app.models.enums import UserRole
    expected_roles = ['admin', 'directeur', 'responsable_axe', 'chercheur', 'doctorant', 'partenaire', 'visiteur']
    actual_roles = [r.value for r in UserRole]
    missing_roles = [r for r in expected_roles if r not in actual_roles]
    if not missing_roles:
        check("Hiérarchie des rôles complète", "OK", f"Rôles: {', '.join(actual_roles)}")
    else:
        check("Hiérarchie des rôles complète", "FAIL", f"Manquant: {', '.join(missing_roles)}")
except Exception as e:
    check("Hiérarchie des rôles complète", "FAIL", str(e))

# ============================================================================
# Etape 6 - Système de Permissions Granulaires
# ============================================================================
print('\n' + '='*70)
print('ETAPE 6: SYSTEME DE PERMISSIONS GRANULAIRES')
print('='*70)

try:
    from app.models.enums import PermissionName
    required_permissions = [
        'publication.create', 'publication.read', 'publication.update', 'publication.delete',
        'projet.create', 'projet.read', 'projet.update', 'projet.delete',
        'dataset.create', 'dataset.read', 'dataset.update', 'dataset.delete',
        'evenement.create', 'evenement.read', 'evenement.update', 'evenement.delete',
        'user.manage', 'role.manage', 'axe.manage', 'partenaire.manage'
    ]
    actual_permissions = [p.value for p in PermissionName]
    missing_perms = [p for p in required_permissions if p not in actual_permissions]
    if not missing_perms:
        check("Permissions minimales existent", "OK", f"Total: {len(actual_permissions)} permissions")
    else:
        check("Permissions minimales existent", "FAIL", f"Manquant: {', '.join(missing_perms)}")
except Exception as e:
    check("Permissions minimales existent", "FAIL", str(e))

# ============================================================================
# Etape 7 - Workflow de Validation
# ============================================================================
print('\n' + '='*70)
print('ETAPE 7: WORKFLOW DE VALIDATION')
print('='*70)

try:
    from app.models.enums import ValidationStatus
    expected_statuses = ['draft', 'pending', 'approved', 'rejected', 'archived']
    actual_statuses = [s.value for s in ValidationStatus]
    missing_statuses = [s for s in expected_statuses if s not in actual_statuses]
    if not missing_statuses:
        check("Statuts de validation complets", "OK", f"Statuts: {', '.join(actual_statuses)}")
    else:
        check("Statuts de validation complets", "FAIL", f"Manquant: {', '.join(missing_statuses)}")
except Exception as e:
    check("Statuts de validation complets", "FAIL", str(e))

try:
    from app.services.workflow_service import WorkflowService
    check("Service Workflow existe", "OK")
except ImportError as e:
    check("Service Workflow existe", "FAIL", str(e))

# Check workflow logic
try:
    from app.models.enums import ValidationStatus, UserRole
    from app.services.workflow_service import WorkflowService
    
    # Test chercheur -> APPROVED
    class MockUser:
        def __init__(self, role_name):
            self.role = type('obj', (object,), {'name': role_name})()
            self.is_active = True
    
    chercheur = MockUser(UserRole.CHERCHEUR.value)
    doctorant = MockUser(UserRole.DOCTORANT.value)
    admin = MockUser(UserRole.ADMIN.value)
    
    c_status = WorkflowService.get_default_validation_status(chercheur)
    d_status = WorkflowService.get_default_validation_status(doctorant)
    a_status = WorkflowService.get_default_validation_status(admin)
    
    if c_status == ValidationStatus.APPROVED and d_status == ValidationStatus.PENDING and a_status == ValidationStatus.APPROVED:
        check("Règles workflow correctes", "OK", 
              f"Chercheur→{c_status}, Doctorant→{d_status}, Admin→{a_status}")
    else:
        check("Règles workflow correctes", "FAIL",
              f"Chercheur→{c_status}, Doctorant→{d_status}, Admin→{a_status}")
except Exception as e:
    check("Règles workflow correctes", "FAIL", str(e))

# Check validate/reject endpoints exist
try:
    import inspect
    from app.api.routes import publications, projets, datasets, evenements
    
    routes_to_check = [
        (publications, 'validate_publication', 'reject_publication'),
        (projets, 'validate_projet', 'reject_projet'),
        (datasets, 'validate_dataset', 'reject_dataset'),
        (evenements, 'validate_evenement', 'reject_evenement'),
    ]
    
    all_ok = True
    for module, validate_func, reject_func in routes_to_check:
        if not (hasattr(module, validate_func) and hasattr(module, reject_func)):
            all_ok = False
            break
    
    if all_ok:
        check("Endpoints validate/reject existent", "OK", "publications, projets, datasets, evenements")
    else:
        check("Endpoints validate/reject existent", "FAIL", "Certains endpoints manquants")
except Exception as e:
    check("Endpoints validate/reject existent", "FAIL", str(e))

# ============================================================================
# Etape 8 - Publications Scientifiques
# ============================================================================
print('\n' + '='*70)
print('ETAPE 8: PUBLICATIONS SCIENTIFIQUES')
print('='*70)

try:
    from app.models.enums import PublicationType
    expected_types = ['article', 'conference', 'chapitre', 'rapport', 'these', 'memoire']
    actual_types = [t.value for t in PublicationType]
    missing_types = [t for t in expected_types if t not in actual_types]
    if not missing_types:
        check("Types de publications complets", "OK", f"Types: {', '.join(actual_types)}")
    else:
        check("Types de publications complets", "FAIL", f"Manquant: {', '.join(missing_types)}")
except Exception as e:
    check("Types de publications complets", "FAIL", str(e))

# ============================================================================
# Etape 9 - Projets
# ============================================================================
print('\n' + '='*70)
print('ETAPE 9: PROJETS')
print('='*70)

try:
    from app.models.projet import Projet
    required_attrs = ['titre', 'description', 'date_debut', 'date_fin', 'statut', 'responsable_id']
    actual_attrs = [col.name for col in Projet.__table__.columns]
    missing_attrs = [a for a in required_attrs if a not in actual_attrs]
    if not missing_attrs:
        check("Modèle Projet complet", "OK")
    else:
        check("Modèle Projet complet", "FAIL", f"Manquant: {', '.join(missing_attrs)}")
except Exception as e:
    check("Modèle Projet complet", "FAIL", str(e))

# ============================================================================
# Etape 10 - Datasets
# ============================================================================
print('\n' + '='*70)
print('ETAPE 10: DATASETS')
print('='*70)

try:
    from app.models.dataset import Dataset
    required_attrs = ['nom', 'description', 'licence', 'version', 'date_publication']
    actual_attrs = [col.name for col in Dataset.__table__.columns]
    missing_attrs = [a for a in required_attrs if a not in actual_attrs]
    if not missing_attrs:
        check("Modèle Dataset complet", "OK")
    else:
        check("Modèle Dataset complet", "FAIL", f"Manquant: {', '.join(missing_attrs)}")
except Exception as e:
    check("Modèle Dataset complet", "FAIL", str(e))

# ============================================================================
# Etape 11 - Partenaires et Financements
# ============================================================================
print('\n' + '='*70)
print('ETAPE 11: PARTENAIRES ET FINANCEMENTS')
print('='*70)

try:
    from app.models.partenaire import Partenaire
    from app.models.bailleur import Bailleur
    check("Modèles Partenaire et Bailleur existent", "OK")
except ImportError as e:
    check("Modèles Partenaire et Bailleur existent", "FAIL", str(e))

# ============================================================================
# Etape 12 - Actualités (MISSING!)
# ============================================================================
print('\n' + '='*70)
print('ETAPE 12: ACTUALITES')
print('='*70)

try:
    from app.models.actualite import Actualite
    check("Modèle Actualité existe", "OK")
except ImportError:
    check("Modèle Actualité existe", "MISSING", "Fichier app/models/actualite.py manquant")

try:
    from app.schemas.actualite import ActualiteCreate, ActualiteResponse, ActualiteUpdate
    check("Schemas Actualité existent", "OK")
except ImportError:
    check("Schemas Actualité existent", "MISSING", "Fichier app/schemas/actualite.py manquant")

try:
    from app.api.routes import actualites
    check("Routes Actualité existent", "OK")
except ImportError:
    check("Routes Actualité existent", "MISSING", "Fichier app/api/routes/actualites.py manquant")

# ============================================================================
# Etape 13 - Multilingue
# ============================================================================
print('\n' + '='*70)
print('ETAPE 13: MULTILINGUE')
print('='*70)

# Check if there's any i18n support
try:
    import os
    has_locale = os.path.exists('app/locales') or os.path.exists('app/translations')
    if has_locale:
        check("Support multilingue", "OK", "Dossier de traduction trouvé")
    else:
        check("Support multilingue", "WARN", "Aucun dossier de traduction trouvé")
except Exception as e:
    check("Support multilingue", "FAIL", str(e))

# ============================================================================
# Etape 14 - Base de Données
# ============================================================================
print('\n' + '='*70)
print('ETAPE 14: BASE DE DONNEES')
print('='*70)

try:
    from app.db.session import Base, get_db
    check("Configuration DB existe", "OK")
except ImportError as e:
    check("Configuration DB existe", "FAIL", str(e))

try:
    # Check migrations directory
    import os
    migrations_dir = Path('migrations/versions')
    if migrations_dir.exists():
        migrations = list(migrations_dir.glob('*.py'))
        check("Migrations existent", "OK", f"{len(migrations)} fichiers de migration")
    else:
        check("Migrations existent", "FAIL", "Dossier migrations/versions manquant")
except Exception as e:
    check("Migrations existent", "FAIL", str(e))

# ============================================================================
# Etape 15 - Sécurité
# ============================================================================
print('\n' + '='*70)
print('ETAPE 15: SECURITE')
print('='*70)

try:
    from app.core.security import create_access_token, verify_password
    check("Sécurité JWT existe", "OK")
except ImportError as e:
    check("Sécurité JWT existe", "FAIL", str(e))

# Check for rate limiting
try:
    import os
    main_file = Path('app/main.py')
    if main_file.exists():
        content = main_file.read_text(encoding='utf-8')
        if 'RateLimit' in content or 'rate_limit' in content:
            check("Rate Limiting", "OK")
        else:
            check("Rate Limiting", "WARN", "Non configuré")
except Exception:
    check("Rate Limiting", "WARN", "Non vérifiable")

# Check for audit logs
try:
    from app.models.audit_log import AuditLog
    check("Audit Logs", "OK")
except ImportError:
    check("Audit Logs", "WARN", "Modèle AuditLog manquant")

# ============================================================================
# Etape 16 - Performance
# ============================================================================
print('\n' + '='*70)
print('ETAPE 16: PERFORMANCE')
print('='*70)

try:
    from app.core.pagination import PaginatedResponse, PaginationParams
    check("Pagination existe", "OK")
except ImportError as e:
    check("Pagination existe", "FAIL", str(e))

try:
    from app.core.cache import cache
    check("Cache configuré", "OK")
except ImportError:
    check("Cache configuré", "WARN", "Module cache non trouvé")

# ============================================================================
# RESUME
# ============================================================================
print('\n' + '='*70)
print('RESUME')
print('='*70)

ok_count = sum(1 for r in results if r['status'] == 'OK')
fail_count = sum(1 for r in results if r['status'] == 'FAIL')
warn_count = sum(1 for r in results if r['status'] == 'WARN')
missing_count = sum(1 for r in results if r['status'] == 'MISSING')
total_count = len(results)

print(f"Total vérifications: {total_count}")
print(f"  ✓ OK: {ok_count}")
print(f"  ✗ FAIL: {fail_count}")
print(f"  ⚠ WARN: {warn_count}")
print(f"  - MISSING: {missing_count}")

print('\n' + '='*70)
print('PRIORITES HAUTES (Etape 5, 6, 7)')
print('='*70)

# Extract high priority checks (Etape 5, 6, 7)
high_priority = [r for r in results if any(etape in r['description'] for etape in ['AUTHENTIFICATION', 'PERMISSIONS', 'WORKFLOW'])]

for r in high_priority:
    symbol = {'OK': '✓', 'FAIL': '✗', 'WARN': '⚠', 'MISSING': '-'}[r['status']]
    print(f'{symbol} {r["status"]:8} | {r["description"]}')
    if r['details']:
        print(f'           | {r["details"]}')

high_priority_ok = sum(1 for r in high_priority if r['status'] == 'OK')
high_priority_total = len(high_priority)

print(f'\nRésultat priorités hautes: {high_priority_ok}/{high_priority_total} ✓')

if high_priority_ok == high_priority_total:
    print('\n✅ TOUTES LES PRIORITES HAUTES SONT IMPLEMENTEES!')
else:
    print('\n⚠️  Certaines priorités hautes manquent!')

print('\n' + '='*70)
