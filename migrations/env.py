import sys
import os

# Add parent directory to path so we can import app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ===========================================
# Import all models for autogenerate support
# ===========================================
from app.db.session import Base
from app.models.user import User
from app.models.actualite import Actualite
from app.models.audit_log import AuditLog
from app.models.chercheur import Chercheur
from app.models.axe import Axe
from app.models.publication import Publication
from app.models.affiliation import Affiliation
from app.models.rediger import Rediger
from app.models.dataset import Dataset
from app.models.bailleur import Bailleur
from app.models.directeur import Directeur
from app.models.evenement import Evenement
from app.models.financer import Financer
from app.models.inscription import Inscription
from app.models.partenaire import Partenaire
from app.models.partenariat_projet import PartenariatProjet
from app.models.participer_projet import ParticiperProjet
from app.models.projet import Projet
from app.models.publication_dataset import PublicationDataset
from app.models.responsable_axe import ResponsableAxe
from app.models.simulation import Simulation
from app.models.supervision import Supervision
from app.models.telechargement import Telechargement
from app.models.permission import Permission
from app.models.role import Role
from app.models.role_permission import RolePermission

# Set target_metadata to Base.metadata for autogenerate
target_metadata = Base.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
