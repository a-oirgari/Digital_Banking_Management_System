from datetime import UTC, datetime
from decimal import Decimal
from enum import StrEnum

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class TransactionType(StrEnum):
    DEPOT = "DEPOT"
    RETRAIT = "RETRAIT"
    VIREMENT = "VIREMENT"


class Transaction(Base):
    __tablename__ = "transactions"
    __table_args__ = (CheckConstraint("montant > 0", name="ck_transaction_montant_positif"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    type: Mapped[TransactionType] = mapped_column(
        Enum(TransactionType, native_enum=False, length=20)
    )
    montant: Mapped[Decimal] = mapped_column(Numeric(15, 2))
    date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), index=True
    )
    motif: Mapped[str | None] = mapped_column(String(255))


    depot: Mapped["Depot | None"] = relationship(back_populates="transaction", uselist=False)
    retrait: Mapped["Retrait | None"] = relationship(back_populates="transaction", uselist=False)
    virement: Mapped["Virement | None"] = relationship(back_populates="transaction", uselist=False)


class Depot(Base):
    __tablename__ = "depots"


    id_transaction: Mapped[int] = mapped_column(ForeignKey("transactions.id"), primary_key=True)
    id_compte: Mapped[int] = mapped_column(ForeignKey("comptes.id"), index=True)
    transaction: Mapped[Transaction] = relationship(back_populates="depot")


class Retrait(Base):
    __tablename__ = "retraits"

    id_transaction: Mapped[int] = mapped_column(ForeignKey("transactions.id"), primary_key=True)
    id_compte: Mapped[int] = mapped_column(ForeignKey("comptes.id"), index=True)
    transaction: Mapped[Transaction] = relationship(back_populates="retrait")


class Virement(Base):
    __tablename__ = "virements"

    id_transaction: Mapped[int] = mapped_column(ForeignKey("transactions.id"), primary_key=True)
    id_compte_source: Mapped[int] = mapped_column(ForeignKey("comptes.id"), index=True)
    id_compte_destination: Mapped[int] = mapped_column(ForeignKey("comptes.id"), index=True)
    transaction: Mapped[Transaction] = relationship(back_populates="virement")