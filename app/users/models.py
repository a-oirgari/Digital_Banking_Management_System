from enum import StrEnum

from sqlalchemy import Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class RoleName(StrEnum):
    CLIENT = "CLIENT"
    GESTIONNAIRE = "GESTIONNAIRE"
    ADMIN = "ADMIN"


class UserStatus(StrEnum):
    ACTIF = "ACTIF"
    BLOQUE = "BLOQUE"


class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[RoleName] = mapped_column(
        Enum(RoleName, native_enum=False, length=20), unique=True
    )


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(100))
    prenom: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    mot_de_passe_hash: Mapped[str | None] = mapped_column(String(255), default=None)

    statut: Mapped[UserStatus] = mapped_column(
        Enum(UserStatus, native_enum=False, length=20), default=UserStatus.ACTIF
    )
    id_role: Mapped[int] = mapped_column(ForeignKey("roles.id"))


    role: Mapped[Role] = relationship(lazy="joined")