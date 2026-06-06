from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, ForeignKey, String, TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class User(Base):
    __tablename__ = "user"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    last_login: Mapped[Optional[datetime]] = mapped_column(TIMESTAMP, nullable=True)
    
    # Role-based access control
    role_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("role.id", ondelete="SET NULL"),
        nullable=True,
        default=None
    )
    
    # Relations ORM
    role: Mapped[Optional["Role"]] = relationship(
        "Role",
        back_populates="users"
    )
    
    chercheur: Mapped[Optional["Chercheur"]] = relationship(
        "Chercheur",
        back_populates="user",
        uselist=False
    )
    
    # Publications validées par cet utilisateur
    publications_validees: Mapped[list["Publication"]] = relationship(
        "Publication",
        back_populates="validateur",
        foreign_keys="Publication.validateur_id"
    )
    
    # Projets validés par cet utilisateur
    projets_valides: Mapped[list["Projet"]] = relationship(
        "Projet",
        back_populates="validateur",
        foreign_keys="Projet.validateur_id"
    )
    
    # Datasets validés par cet utilisateur
    datasets_valides: Mapped[list["Dataset"]] = relationship(
        "Dataset",
        back_populates="validateur",
        foreign_keys="Dataset.validateur_id"
    )
    
    # Événements validés par cet utilisateur
    evenements_valides: Mapped[list["Evenement"]] = relationship(
        "Evenement",
        back_populates="validateur",
        foreign_keys="Evenement.validateur_id"
    )
    
    # Actualités créées par cet utilisateur
    actualites: Mapped[list["Actualite"]] = relationship(
        "Actualite",
        back_populates="auteur",
        foreign_keys="Actualite.auteur_id"
    )
    
    # Actualités validées par cet utilisateur
    actualites_validees: Mapped[list["Actualite"]] = relationship(
        "Actualite",
        back_populates="validateur",
        foreign_keys="Actualite.validateur_id"
    )
