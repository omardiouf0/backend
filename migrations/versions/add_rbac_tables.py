"""Add RBAC support to existing tables.

This migration adds the role_id column to user table and migrates
the existing role string values to the new RBAC system.

Note: The role, permission, and role_permission tables already exist.

Revision ID: add_rbac_tables
Revises: f5bf0cae30a9
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'add_rbac_tables'
down_revision: Union[str, Sequence[str], None] = 'f5bf0cae30a9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema - add role_id to user and migrate data."""
    
    # Add role_id column to user table (nullable for now)
    op.add_column('user', sa.Column('role_id', sa.Integer(), nullable=True))
    
    # Create foreign key from user to role
    op.create_foreign_key(
        'user_role_id_fkey',
        'user', 'role', ['role_id'], ['id'], ondelete='SET NULL'
    )
    
    # Insert default roles (if they don't exist)
    # Check if roles already exist
    conn = op.get_bind()
    
    # Check if admin role exists
    result = conn.execute(sa.text("SELECT COUNT(*) FROM role WHERE name = 'admin'"))
    if result.scalar() == 0:
        # Insert all roles
        op.bulk_insert(
            sa.table('role',
                sa.column('id', sa.Integer),
                sa.column('name', sa.String),
                sa.column('description', sa.String),
                sa.column('is_default', sa.Boolean)
            ),
            [
                {'id': 1, 'name': 'visiteur', 'description': 'Accès lecture publique uniquement', 'is_default': True},
                {'id': 2, 'name': 'doctorant', 'description': 'Peut créer du contenu mais validation obligatoire', 'is_default': False},
                {'id': 3, 'name': 'chercheur', 'description': 'Peut publier directement, gérer ses contenus', 'is_default': False},
                {'id': 4, 'name': 'responsable_axe', 'description': 'Gestion de son axe et validation des contenus', 'is_default': False},
                {'id': 5, 'name': 'directeur', 'description': 'Supervision scientifique, gestion des axes', 'is_default': False},
                {'id': 6, 'name': 'partenaire', 'description': 'Accès limité aux collaborations', 'is_default': False},
                {'id': 7, 'name': 'admin', 'description': 'Accès total au système', 'is_default': False},
            ]
        )
        
        # Insert all permissions
        permissions = [
            # Publication permissions
            {'name': 'publication.create', 'description': 'Créer une publication', 'resource': 'publication', 'action': 'create'},
            {'name': 'publication.read', 'description': 'Lire une publication', 'resource': 'publication', 'action': 'read'},
            {'name': 'publication.update', 'description': 'Modifier une publication', 'resource': 'publication', 'action': 'update'},
            {'name': 'publication.delete', 'description': 'Supprimer une publication', 'resource': 'publication', 'action': 'delete'},
            {'name': 'publication.validate', 'description': 'Valider une publication', 'resource': 'publication', 'action': 'validate'},
            
            # Projet permissions
            {'name': 'projet.create', 'description': 'Créer un projet', 'resource': 'projet', 'action': 'create'},
            {'name': 'projet.read', 'description': 'Lire un projet', 'resource': 'projet', 'action': 'read'},
            {'name': 'projet.update', 'description': 'Modifier un projet', 'resource': 'projet', 'action': 'update'},
            {'name': 'projet.delete', 'description': 'Supprimer un projet', 'resource': 'projet', 'action': 'delete'},
            {'name': 'projet.validate', 'description': 'Valider un projet', 'resource': 'projet', 'action': 'validate'},
            
            # Dataset permissions
            {'name': 'dataset.create', 'description': 'Créer un dataset', 'resource': 'dataset', 'action': 'create'},
            {'name': 'dataset.read', 'description': 'Lire un dataset', 'resource': 'dataset', 'action': 'read'},
            {'name': 'dataset.update', 'description': 'Modifier un dataset', 'resource': 'dataset', 'action': 'update'},
            {'name': 'dataset.delete', 'description': 'Supprimer un dataset', 'resource': 'dataset', 'action': 'delete'},
            {'name': 'dataset.validate', 'description': 'Valider un dataset', 'resource': 'dataset', 'action': 'validate'},
            
            # Evenement permissions
            {'name': 'evenement.create', 'description': 'Créer un événement', 'resource': 'evenement', 'action': 'create'},
            {'name': 'evenement.read', 'description': 'Lire un événement', 'resource': 'evenement', 'action': 'read'},
            {'name': 'evenement.update', 'description': 'Modifier un événement', 'resource': 'evenement', 'action': 'update'},
            {'name': 'evenement.delete', 'description': 'Supprimer un événement', 'resource': 'evenement', 'action': 'delete'},
            {'name': 'evenement.validate', 'description': 'Valider un événement', 'resource': 'evenement', 'action': 'validate'},
            
            # Axe permissions
            {'name': 'axe.create', 'description': 'Créer un axe', 'resource': 'axe', 'action': 'create'},
            {'name': 'axe.read', 'description': 'Lire un axe', 'resource': 'axe', 'action': 'read'},
            {'name': 'axe.update', 'description': 'Modifier un axe', 'resource': 'axe', 'action': 'update'},
            {'name': 'axe.delete', 'description': 'Supprimer un axe', 'resource': 'axe', 'action': 'delete'},
            {'name': 'axe.manage', 'description': 'Gérer un axe (responsable)', 'resource': 'axe', 'action': 'manage'},
            
            # User permissions
            {'name': 'user.create', 'description': 'Créer un utilisateur', 'resource': 'user', 'action': 'create'},
            {'name': 'user.read', 'description': 'Lire un utilisateur', 'resource': 'user', 'action': 'read'},
            {'name': 'user.update', 'description': 'Modifier un utilisateur', 'resource': 'user', 'action': 'update'},
            {'name': 'user.delete', 'description': 'Supprimer un utilisateur', 'resource': 'user', 'action': 'delete'},
            {'name': 'user.manage', 'description': 'Gérer les utilisateurs', 'resource': 'user', 'action': 'manage'},
            
            # Role permissions
            {'name': 'role.manage', 'description': 'Gérer les rôles', 'resource': 'role', 'action': 'manage'},
            
            # Partenaire permissions
            {'name': 'partenaire.manage', 'description': 'Gérer les partenaires', 'resource': 'partenaire', 'action': 'manage'},
            
            # System permissions
            {'name': 'system.admin', 'description': 'Accès administrateur système', 'resource': 'system', 'action': 'admin'},
        ]
        
        op.bulk_insert(
            sa.table('permission',
                sa.column('id', sa.Integer),
                sa.column('name', sa.String),
                sa.column('description', sa.String),
                sa.column('resource', sa.String),
                sa.column('action', sa.String)
            ),
            [{'id': i+1, **p} for i, p in enumerate(permissions)]
        )
        
        # Assign permissions to roles
        # Visiteur role (id=1): only read permissions
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 1, id FROM permission 
            WHERE name LIKE '%read'
        """)
        
        # Doctorant role (id=2): create + read + update
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 2, id FROM permission 
            WHERE name LIKE '%create' OR name LIKE '%read' OR name LIKE '%update'
        """)
        
        # Chercheur role (id=3): create, read, update, delete (no validate, no manage)
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 3, id FROM permission 
            WHERE name NOT LIKE '%manage' AND name != 'system.admin' 
            AND name NOT LIKE '%validate'
        """)
        
        # Responsable d'axe role (id=4): almost everything
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 4, id FROM permission 
            WHERE name != 'system.admin'
        """)
        
        # Directeur role (id=5): almost everything
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 5, id FROM permission 
            WHERE name != 'system.admin'
        """)
        
        # Partenaire role (id=6): limited access
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 6, id FROM permission 
            WHERE name LIKE '%read' OR name LIKE 'partenaire%'
        """)
        
        # Admin role (id=7): all permissions
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 7, id FROM permission
        """)
    
    # Check if permissions already exist
    result = conn.execute(sa.text("SELECT COUNT(*) FROM permission"))
    if result.scalar() == 0:
        # Insert all permissions (same as above)
        permissions = [
            # Publication permissions
            {'name': 'publication.create', 'description': 'Créer une publication', 'resource': 'publication', 'action': 'create'},
            {'name': 'publication.read', 'description': 'Lire une publication', 'resource': 'publication', 'action': 'read'},
            {'name': 'publication.update', 'description': 'Modifier une publication', 'resource': 'publication', 'action': 'update'},
            {'name': 'publication.delete', 'description': 'Supprimer une publication', 'resource': 'publication', 'action': 'delete'},
            {'name': 'publication.validate', 'description': 'Valider une publication', 'resource': 'publication', 'action': 'validate'},
            
            # Projet permissions
            {'name': 'projet.create', 'description': 'Créer un projet', 'resource': 'projet', 'action': 'create'},
            {'name': 'projet.read', 'description': 'Lire un projet', 'resource': 'projet', 'action': 'read'},
            {'name': 'projet.update', 'description': 'Modifier un projet', 'resource': 'projet', 'action': 'update'},
            {'name': 'projet.delete', 'description': 'Supprimer un projet', 'resource': 'projet', 'action': 'delete'},
            {'name': 'projet.validate', 'description': 'Valider un projet', 'resource': 'projet', 'action': 'validate'},
            
            # Dataset permissions
            {'name': 'dataset.create', 'description': 'Créer un dataset', 'resource': 'dataset', 'action': 'create'},
            {'name': 'dataset.read', 'description': 'Lire un dataset', 'resource': 'dataset', 'action': 'read'},
            {'name': 'dataset.update', 'description': 'Modifier un dataset', 'resource': 'dataset', 'action': 'update'},
            {'name': 'dataset.delete', 'description': 'Supprimer un dataset', 'resource': 'dataset', 'action': 'delete'},
            {'name': 'dataset.validate', 'description': 'Valider un dataset', 'resource': 'dataset', 'action': 'validate'},
            
            # Evenement permissions
            {'name': 'evenement.create', 'description': 'Créer un événement', 'resource': 'evenement', 'action': 'create'},
            {'name': 'evenement.read', 'description': 'Lire un événement', 'resource': 'evenement', 'action': 'read'},
            {'name': 'evenement.update', 'description': 'Modifier un événement', 'resource': 'evenement', 'action': 'update'},
            {'name': 'evenement.delete', 'description': 'Supprimer un événement', 'resource': 'evenement', 'action': 'delete'},
            {'name': 'evenement.validate', 'description': 'Valider un événement', 'resource': 'evenement', 'action': 'validate'},
            
            # Axe permissions
            {'name': 'axe.create', 'description': 'Créer un axe', 'resource': 'axe', 'action': 'create'},
            {'name': 'axe.read', 'description': 'Lire un axe', 'resource': 'axe', 'action': 'read'},
            {'name': 'axe.update', 'description': 'Modifier un axe', 'resource': 'axe', 'action': 'update'},
            {'name': 'axe.delete', 'description': 'Supprimer un axe', 'resource': 'axe', 'action': 'delete'},
            {'name': 'axe.manage', 'description': 'Gérer un axe (responsable)', 'resource': 'axe', 'action': 'manage'},
            
            # User permissions
            {'name': 'user.create', 'description': 'Créer un utilisateur', 'resource': 'user', 'action': 'create'},
            {'name': 'user.read', 'description': 'Lire un utilisateur', 'resource': 'user', 'action': 'read'},
            {'name': 'user.update', 'description': 'Modifier un utilisateur', 'resource': 'user', 'action': 'update'},
            {'name': 'user.delete', 'description': 'Supprimer un utilisateur', 'resource': 'user', 'action': 'delete'},
            {'name': 'user.manage', 'description': 'Gérer les utilisateurs', 'resource': 'user', 'action': 'manage'},
            
            # Role permissions
            {'name': 'role.manage', 'description': 'Gérer les rôles', 'resource': 'role', 'action': 'manage'},
            
            # Partenaire permissions
            {'name': 'partenaire.manage', 'description': 'Gérer les partenaires', 'resource': 'partenaire', 'action': 'manage'},
            
            # System permissions
            {'name': 'system.admin', 'description': 'Accès administrateur système', 'resource': 'system', 'action': 'admin'},
        ]
        
        op.bulk_insert(
            sa.table('permission',
                sa.column('id', sa.Integer),
                sa.column('name', sa.String),
                sa.column('description', sa.String),
                sa.column('resource', sa.String),
                sa.column('action', sa.String)
            ),
            [{'id': i+1, **p} for i, p in enumerate(permissions)]
        )
        
        # Assign permissions to roles
        # Visiteur role (id=1): only read permissions
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 1, id FROM permission 
            WHERE name LIKE '%read'
        """)
        
        # Doctorant role (id=2): create + read + update
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 2, id FROM permission 
            WHERE name LIKE '%create' OR name LIKE '%read' OR name LIKE '%update'
        """)
        
        # Chercheur role (id=3): create, read, update, delete (no validate, no manage)
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 3, id FROM permission 
            WHERE name NOT LIKE '%manage' AND name != 'system.admin' 
            AND name NOT LIKE '%validate'
        """)
        
        # Responsable d'axe role (id=4): almost everything
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 4, id FROM permission 
            WHERE name != 'system.admin'
        """)
        
        # Directeur role (id=5): almost everything
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 5, id FROM permission 
            WHERE name != 'system.admin'
        """)
        
        # Partenaire role (id=6): limited access
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 6, id FROM permission 
            WHERE name LIKE '%read' OR name LIKE 'partenaire%'
        """)
        
        # Admin role (id=7): all permissions
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 7, id FROM permission
        """)
    
    # Check if role_permission has data
    result = conn.execute(sa.text("SELECT COUNT(*) FROM role_permission"))
    if result.scalar() == 0:
        # Assign permissions to roles (same as above)
        # Visiteur role (id=1): only read permissions
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 1, id FROM permission 
            WHERE name LIKE '%read'
        """)
        
        # Doctorant role (id=2): create + read + update
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 2, id FROM permission 
            WHERE name LIKE '%create' OR name LIKE '%read' OR name LIKE '%update'
        """)
        
        # Chercheur role (id=3): create, read, update, delete (no validate, no manage)
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 3, id FROM permission 
            WHERE name NOT LIKE '%manage' AND name != 'system.admin' 
            AND name NOT LIKE '%validate'
        """)
        
        # Responsable d'axe role (id=4): almost everything
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 4, id FROM permission 
            WHERE name != 'system.admin'
        """)
        
        # Directeur role (id=5): almost everything
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 5, id FROM permission 
            WHERE name != 'system.admin'
        """)
        
        # Partenaire role (id=6): limited access
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 6, id FROM permission 
            WHERE name LIKE '%read' OR name LIKE 'partenaire%'
        """)
        
        # Admin role (id=7): all permissions
        op.execute("""
            INSERT INTO role_permission (role_id, permission_id)
            SELECT 7, id FROM permission
        """)
    
    # Migrate existing users from role string to role_id
    # Map old role strings to new role IDs
    op.execute("""
        UPDATE "user"
        SET role_id = CASE
            WHEN role = 'admin' THEN 7
            WHEN role = 'directeur' THEN 5
            WHEN role = 'responsable_axe' THEN 4
            WHEN role = 'chercheur' THEN 3
            WHEN role = 'doctorant' THEN 2
            WHEN role = 'partenaire' THEN 6
            ELSE 1
        END
        WHERE role_id IS NULL
    """)
    
    # Make role_id non-nullable
    op.alter_column('user', 'role_id', nullable=False)
    
    # Drop the old role column
    op.drop_column('user', 'role')


def downgrade() -> None:
    """Downgrade schema - restore old role column."""
    
    # Add back the old role column
    op.add_column('user', sa.Column('role', sa.String(length=20), nullable=False, server_default='visiteur'))
    
    # Migrate role_id back to role string
    op.execute("""
        UPDATE "user"
        SET role = CASE
            WHEN role_id = 7 THEN 'admin'
            WHEN role_id = 5 THEN 'directeur'
            WHEN role_id = 4 THEN 'responsable_axe'
            WHEN role_id = 3 THEN 'chercheur'
            WHEN role_id = 2 THEN 'doctorant'
            WHEN role_id = 6 THEN 'partenaire'
            ELSE 'visiteur'
        END
        WHERE role_id IS NOT NULL
    """)
    
    # Drop foreign key and role_id column
    op.drop_constraint('user_role_id_fkey', 'user', type_='foreignkey')
    op.drop_column('user', 'role_id')
