from datetime import UTC, datetime, time, timedelta
from decimal import Decimal

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, selectinload

from app.core.pagination import PaginationParams, apply_sort, paginate
from app.transactions.models import Depot, Retrait, Transaction, Virement
from app.transactions.schemas import TransactionFilters


class TransactionRepository:
    def __init__(self, db: Session):
        self.db = db

    def add(self, transaction: Transaction) -> Transaction:
        self.db.add(transaction)
        self.db.flush()
        return transaction

    def sum_withdrawals_since(self, account_id: int, since: datetime) -> Decimal:

        stmt = (
            select(func.coalesce(func.sum(Transaction.montant), 0))
            .select_from(Transaction)
            .join(Retrait, Retrait.id_transaction == Transaction.id)
            .where(Retrait.id_compte == account_id, Transaction.date >= since)
        )
        return Decimal(self.db.scalar(stmt))

    def search(
        self,
        pagination: PaginationParams,
        account_ids: list[int] | None,
        f: TransactionFilters,
    ) -> tuple[list[Transaction], int]:
        stmt = select(Transaction).options(
            selectinload(Transaction.depot),
            selectinload(Transaction.retrait),
            selectinload(Transaction.virement),
        )
        if account_ids is not None:  # None = tout voir (admin)
            stmt = stmt.where(
                or_(
                    Transaction.id.in_(
                        select(Depot.id_transaction).where(Depot.id_compte.in_(account_ids))
                    ),
                    Transaction.id.in_(
                        select(Retrait.id_transaction).where(Retrait.id_compte.in_(account_ids))
                    ),
                    # Un virement apparaît dans l'historique des DEUX comptes
                    Transaction.id.in_(
                        select(Virement.id_transaction).where(
                            or_(
                                Virement.id_compte_source.in_(account_ids),
                                Virement.id_compte_destination.in_(account_ids),
                            )
                        )
                    ),
                )
            )
        if f.type:
            stmt = stmt.where(Transaction.type == f.type)
        if f.date_min:
            stmt = stmt.where(Transaction.date >= datetime.combine(f.date_min, time.min, tzinfo=UTC))
        if f.date_max:
            end = datetime.combine(f.date_max + timedelta(days=1), time.min, tzinfo=UTC)
            stmt = stmt.where(Transaction.date < end)
        if f.montant_min is not None:
            stmt = stmt.where(Transaction.montant >= f.montant_min)
        if f.montant_max is not None:
            stmt = stmt.where(Transaction.montant <= f.montant_max)

        stmt = apply_sort(stmt, Transaction, f.sort_by, f.order)
        return paginate(self.db, stmt, pagination)

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()