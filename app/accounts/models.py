from datetime import UTC, datetime
from decimal import Decimal
from enum import StrEnum

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class AccountType(StrEnum):
    COURANT = "COURANT"
    EPARGNE = "EPARGNE"


class AccountStatus(StrEnum):
    ACTIF = "ACTIF"
    BLOQUE = "BLOQUE"


class Compte(Base):
    __tablename__ = "comptes"
    __table_args__ = (
        UniqueConstraint("id_user", "type_compte", name="uq_compte_user_type"),
        CheckConstraint("solde >= 0", name="ck_compte_solde_positif"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    numero_compte: Mapped[str] = mapped_column(String(20), unique=True, index=True)
    solde: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=Decimal("0.00"))
    type_compte: Mapped[AccountType] = mapped_column(
        Enum(AccountType, native_enum=False, length=20)
    )
    statut: Mapped[AccountStatus] = mapped_column(
        Enum(AccountStatus, native_enum=False, length=20), default=AccountStatus.ACTIF
    )
    date_ouverture: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    id_user: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)