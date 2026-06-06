from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings

# Configuration du pool de connexions pour éviter les surcharges
engine = create_engine(
    settings.database_url,
    pool_size=20,           # Nombre de connexions en pool
    max_overflow=10,        # Nombre max de connexions supplémentaires
    pool_pre_ping=True,     # Vérifie la connexion avant utilisation
    pool_recycle=3600,      # Recycle les connexions après 1h
    echo_pool=True          # Logs des activité du pool (désactiver en prod)
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


class Base(DeclarativeBase):
    pass


def get_db():
    """Génère une session de base de données."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
