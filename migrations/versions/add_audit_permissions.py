"""Add permissions for audit log access.

This migration adds the necessary permissions for accessing audit logs
to the permission table and assigns them to admin role.

Revision ID: add_audit_permissions
Revises: add_audit_log_table
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'add_audit_permissions'
down_revision: Union[str, Sequence[str], None] = 'add_audit_log_table'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = ['add_rbac_tables']


def upgrade() -> None:
    """Add audit log permissions."""
    conn = op.get_bind()
    
    # Check if audit permissions already exist
    result = conn.execute(sa.text("SELECT COUNT(*) FROM permission WHERE name LIKE 'audit.%'"))
    if result.scalar() == 0:
        # Insert audit permissions
        permissions = [
            {'name': 'audit.log.read', 'description': 'Lire les logs d\'audit', 'resource': 'audit', 'action': 'read'},
            {'name': 'audit.log.manage', 'description': 'Gérer les logs d\'audit', 'resource': 'audit', 'action': 'manage'},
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
        
        # Assign audit permissions only to admin (id=7)
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 7, id FROM permission 
            WHERE name LIKE 'audit.%' AND NOT EXISTS (
                SELECT 1 FROM role_permission WHERE role_id = 7 AND permission_id = permission.id
            )
        """)


def downgrade() -> None:
    """Remove audit permissions."""
    # Remove role-permission assignments for audit permissions
    op.execute("""
        DELETE FROM role_permission 
        WHERE permission_id IN (SELECT id FROM permission WHERE name LIKE 'audit.%')
    """)
    
    # Remove audit permissions
    op.execute("""
        DELETE FROM permission 
        WHERE name LIKE 'audit.%'
    """)
