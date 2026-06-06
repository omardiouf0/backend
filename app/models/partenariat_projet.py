from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class PartenariatProjet(Base):
    __tablename__ = "partenariat_projet"

    partenaire_id: Mapped[int] = mapped_column(
        ForeignKey("partenaire.id", ondelete="CASCADE"),
        primary_key=True,
    )
    projet_id: Mapped[int] = mapped_column(
        ForeignKey("projet.id", ondelete="CASCADE"),
        primary_key=True,
    )
    axe_id: Mapped[int | None] = mapped_column(
        ForeignKey("axe.id", ondelete="SET NULL"),
        nullable=True
    )
