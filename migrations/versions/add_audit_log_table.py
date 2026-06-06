"""Add audit_log table for security tracking.

This migration adds the audit_log table for tracking all important
actions in the system for security and debugging purposes.

Revision ID: add_audit_log_table
Revises: add_actualite_permissions
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'add_audit_log_table'
down_revision: Union[str, Sequence[str], None] = 'add_actualite_permissions'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = ['add_rbac_tables']


def upgrade() -> None:
    """Create the audit_log table."""
    op.create_table(
        'audit_log',
        sa.Column('id', sa.Integer(), nullable=False, primary_key=True, index=True),
        sa.Column('user_id', sa.Integer(), nullable=True, index=True),
        sa.Column('user_email', sa.String(length=255), nullable=True),
        sa.Column('user_role', sa.String(length=50), nullable=True),
        sa.Column('action', sa.String(length=100), nullable=False, index=True),
        sa.Column('resource_type', sa.String(length=50), nullable=True, index=True),
        sa.Column('resource_id', sa.Integer(), nullable=True, index=True),
        sa.Column('details', sa.JSON(), nullable=True),
        sa.Column('ip_address', sa.String(length=45), nullable=True),
        sa.Column('user_agent', sa.Text(), nullable=True),
        sa.Column('timestamp', sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.Column('status', sa.String(length=20), nullable=False, server_default='success', index=True),
        sa.Column('error_message', sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    """Drop the audit_log table."""
    # Drop table (indexes will be dropped automatically with table in most databases)
    op.drop_table('audit_log')
