"""Add actualite table for news/actualites.

This migration adds the actualite table for managing news and announcements
on the UMMISCO portal.

Revision ID: add_actualite_table
Revises: f5bf0cae30a9
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'add_actualite_table'
down_revision: Union[str, Sequence[str], None] = 'add_rbac_tables'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create the actualite table."""
    op.create_table(
        'actualite',
        sa.Column('id', sa.Integer(), nullable=False, primary_key=True, index=True),
        sa.Column('titre', sa.String(length=200), nullable=False, index=True),
        sa.Column('contenu', sa.Text(), nullable=False),
        sa.Column('titre_en', sa.String(length=200), nullable=True),
        sa.Column('contenu_en', sa.Text(), nullable=True),
        sa.Column('image_url', sa.String(length=500), nullable=True),
        sa.Column('auteur_id', sa.Integer(), nullable=True),
        sa.Column('date_publication', sa.Date(), nullable=False),
        sa.Column('date_creation', sa.Date(), nullable=False),
        sa.Column('date_mise_a_jour', sa.Date(), nullable=True),
        sa.Column('statut_validation', sa.Enum('draft', 'pending', 'approved', 'rejected', 'archived', name='validationstatus'), nullable=False, server_default='pending'),
        sa.Column('validateur_id', sa.Integer(), nullable=True),
        sa.Column('date_validation', sa.Date(), nullable=True),
        sa.Column('commentaire_validation', sa.Text(), nullable=True),
        sa.Column('classification', sa.Enum('public', 'prive', 'protege', name='dataclassification'), nullable=False, server_default='public'),
        sa.ForeignKeyConstraint(('auteur_id',), ['user.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(('validateur_id',), ['user.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    """Drop the actualite table."""
    # Drop table (indexes will be dropped automatically with table in most databases)
    op.drop_table('actualite')
