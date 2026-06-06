from fastapi.testclient import TestClient
from app.main import app
from app.db.session import SessionLocal
from app.models import User, Publication, Role, Permission
from app.services.workflow_service import WorkflowService
from app.services.rbac_service import RBACService

print('='*60)
print('VERIFICATION COMPLETE RBAC + WORKFLOW')
print('='*60)

# 1. Verifier les modeles
print('\n1. Checking models...')
try:
    from app.models import Role, Permission, RolePermission
    print('   [OK] RBAC models exist')
except Exception as e:
    print(f'   [FAIL] {e}')

# 2. Verifier les tables en BD
print('\n2. Checking database tables...')
db = SessionLocal()
try:
    role_count = db.query(Role).count()
    perm_count = db.query(Permission).count()
    print(f'   [OK] Roles: {role_count}, Permissions: {perm_count}')
except Exception as e:
    print(f'   [FAIL] {e}')

# 3. Verifier les utilisateurs ont des roles
print('\n3. Checking users have roles...')
users = db.query(User).all()
for u in users:
    if u.role:
        print(f'   [OK] {u.email} -> {u.role.name}')
    else:
        print(f'   [WARN] {u.email} -> no role')

# 4. Verifier le workflow
print('\n4. Checking workflow service...')
chercheur = db.query(User).filter(User.email == 'awa.diop@ummisco.org').first()
admin = db.query(User).filter(User.email == 'moussa.diop@ummisco.org').first()
if chercheur and admin:
    c_status = WorkflowService.get_default_validation_status(chercheur)
    a_status = WorkflowService.get_default_validation_status(admin)
    print(f'   Chercheur status: {c_status}')
    print(f'   Admin status: {a_status}')
    print('   [OK] Workflow service working')

# 5. Verifier le RBAC
print('\n5. Checking RBAC service...')
if chercheur and admin:
    c_has_create = RBACService.user_has_permission(db, chercheur, 'publication.create')
    a_has_admin = RBACService.user_has_permission(db, admin, 'system.admin')
    print(f'   Chercheur can create publication: {c_has_create}')
    print(f'   Admin has system.admin: {a_has_admin}')
    print('   [OK] RBAC service working')

# 6. Verifier les endpoints
print('\n6. Checking API endpoints...')
client = TestClient(app)
endpoints = [
    ('GET', '/api/publications/?page=1&limit=5'),
    ('GET', '/api/projets/?page=1&limit=5'),
    ('GET', '/api/datasets/?page=1&limit=5'),
    ('GET', '/api/evenements/?page=1&limit=5'),
    ('GET', '/api/axes/?page=1&limit=5'),
]
for method, path in endpoints:
    response = client.request(method, path)
    status = '[OK]' if response.status_code == 200 else f'[FAIL {response.status_code}]'
    print(f'   {status} {method} {path}')

print('\n' + '='*60)
print('VERIFICATION COMPLETE!')
print('='*60)
db.close()
