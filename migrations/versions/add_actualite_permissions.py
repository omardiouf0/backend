"""Add permissions for actualite (news/announcements) module.

This migration adds the necessary permissions for the actualite module
to the permission table and assigns them to appropriate roles.

Revision ID: add_actualite_permissions
Revises: add_actualite_table
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'add_actualite_permissions'
down_revision: Union[str, Sequence[str], None] = 'add_actualite_table'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = ['add_rbac_tables']


def upgrade() -> None:
    """Add actualite permissions and assign to roles."""
    conn = op.get_bind()
    
    # Check if actualite permissions already exist
    result = conn.execute(sa.text("SELECT COUNT(*) FROM permission WHERE name LIKE 'actualite.%'"))
    if result.scalar() == 0:
        # Insert actualite permissions (without specifying id - let DB auto-generate)
        permissions = [
            {'name': 'actualite.create', 'description': 'Créer une actualité', 'resource': 'actualite', 'action': 'create'},
            {'name': 'actualite.read', 'description': 'Lire une actualité', 'resource': 'actualite', 'action': 'read'},
            {'name': 'actualite.update', 'description': 'Modifier une actualité', 'resource': 'actualite', 'action': 'update'},
            {'name': 'actualite.delete', 'description': 'Supprimer une actualité', 'resource': 'actualite', 'action': 'delete'},
            {'name': 'actualite.validate', 'description': 'Valider une actualité', 'resource': 'actualite', 'action': 'validate'},
        ]
        
        # Get the next available IDs
        result = conn.execute(sa.text("SELECT COALESCE(MAX(id), 0) + 1 FROM permission"))
        start_id = result.scalar()
        
        # Insert with explicit IDs to avoid conflicts
        for i, perm in enumerate(permissions):
            op.bulk_insert(
                sa.table('permission',
                    sa.column('id', sa.Integer),
                    sa.column('name', sa.String),
                    sa.column('description', sa.String),
                    sa.column('resource', sa.String),
                    sa.column('action', sa.String)
                ),
                [{'id': start_id + i, **perm}]
            )
        
        # Assign permissions to roles
        # Visiteur role (id=1): read only
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 1, id FROM permission 
            WHERE name = 'actualite.read' AND NOT EXISTS (
                SELECT 1 FROM role_permission WHERE role_id = 1 AND permission_id = permission.id
            )
        """)
        
        # Doctorant role (id=2): create, read, update
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 2, id FROM permission 
            WHERE name IN ('actualite.create', 'actualite.read', 'actualite.update')
            AND NOT EXISTS (
                SELECT 1 FROM role_permission WHERE role_id = 2 AND permission_id = permission.id
            )
        """)
        
        # Chercheur role (id=3): create, read, update, delete (no validate, no manage)
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 3, id FROM permission 
            WHERE name LIKE 'actualite.%' AND name != 'actualite.validate'
            AND NOT EXISTS (
                SELECT 1 FROM role_permission WHERE role_id = 3 AND permission_id = permission.id
            )
        """)
        
        # Responsable d'axe role (id=4): all actualite permissions
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 4, id FROM permission 
            WHERE name LIKE 'actualite.%'
            AND NOT EXISTS (
                SELECT 1 FROM role_permission WHERE role_id = 4 AND permission_id = permission.id
            )
        """)
        
        # Directeur role (id=5): all actualite permissions
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 5, id FROM permission 
            WHERE name LIKE 'actualite.%'
            AND NOT EXISTS (
                SELECT 1 FROM role_permission WHERE role_id = 5 AND permission_id = permission.id
            )
        """)
        
        # Partenaire role (id=6): limited access
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 6, id FROM permission 
            WHERE name LIKE 'actualite.%' AND name = 'actualite.read'
            AND NOT EXISTS (
                SELECT 1 FROM role_permission WHERE role_id = 6 AND permission_id = permission.id
            )
        """)
        
        # Admin role (id=7): all permissions
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 7, id FROM permission 
            WHERE name LIKE 'actualite.%'
            AND NOT EXISTS (
                SELECT 1 FROM role_permission WHERE role_id = 7 AND permission_id = permission.id
            )
        """)


def downgrade() -> None:
    """Remove actualite permissions."""
    # Remove role-permission assignments for actualite permissions
    op.execute("""
        DELETE FROM role_permission 
        WHERE permission_id IN (SELECT id FROM permission WHERE name LIKE 'actualite.%')
    """)
    
    # Remove actualite permissions
    op.execute("""
        DELETE FROM permission 
        WHERE name LIKE 'actualite.%'
    """)
