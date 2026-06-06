"""Fix user role constraint to allow admin role

Revision ID: fix_user_role
Revises: 1068e0a34a8d
Create Date: 2026-06-04 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'fix_user_role'
down_revision: Union[str, Sequence[str], None] = '1068e0a34a8d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema - fix user role constraint to allow admin."""
    # Drop the old constraint if it exists with different name
    op.drop_constraint('user_role_check', 'user', type_='check')
    
    # Create the correct constraint that allows admin role
    op.create_check_constraint(
        'ck_user_role',
        'user',
        sa.text("role IN ('chercheur', 'directeur', 'partenaire', 'admin')")
    )


def downgrade() -> None:
    """Downgrade schema - revert to old constraint."""
    # Drop the new constraint
    op.drop_constraint('ck_user_role', 'user', type_='check')
    
    # Recreate the old constraint (without admin)
    op.create_check_constraint(
        'user_role_check',
        'user',
        sa.text("role IN ('chercheur', 'directeur', 'partenaire')")
    )
