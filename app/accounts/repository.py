from sqlalchemy import select
from sqlalchemy.orm import Session

from app.accounts.models import AccountStatus, AccountType, Compte
from app.core.pagination import PaginationParams, apply_sort, paginate


class AccountRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, account_id: int) -> Compte | None:
        return self.db.get(Compte, account_id)

    def get_for_update(self, account_id: int) -> Compte | None:
        return self.db.scalar(select(Compte).where(Compte.id == account_id).with_for_update())

    def get_by_owner_and_type(self, user_id: int, type_compte: AccountType) -> Compte | None:
        return self.db.scalar(
            select(Compte).where(Compte.id_user == user_id, Compte.type_compte == type_compte)
        )

    def number_exists(self, numero: str) -> bool:
        return self.db.scalar(select(Compte.id).where(Compte.numero_compte == numero)) is not None

    def ids_by_owner_ids(self, owner_ids: list[int]) -> list[int]:
        return list(self.db.scalars(select(Compte.id).where(Compte.id_user.in_(owner_ids))))

    def add(self, compte: Compte) -> Compte:
        self.db.add(compte)
        self.db.flush()
        return compte

    def search(
        self,
        pagination: PaginationParams,
        owner_ids: list[int] | None,
        q: str | None,
        type_compte: AccountType | None,
        statut: AccountStatus | None,
        sort_by: str,
        order: str,
    ) -> tuple[list[Compte], int]:
        stmt = select(Compte)
        if owner_ids is not None:
            stmt = stmt.where(Compte.id_user.in_(owner_ids))
        if q:
            stmt = stmt.where(Compte.numero_compte.ilike(f"%{q}%"))
        if type_compte:
            stmt = stmt.where(Compte.type_compte == type_compte)
        if statut:
            stmt = stmt.where(Compte.statut == statut)
        stmt = apply_sort(stmt, Compte, sort_by, order)
        return paginate(self.db, stmt, pagination)

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()