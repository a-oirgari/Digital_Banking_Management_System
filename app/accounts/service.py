from abc import ABC, abstractmethod
from decimal import Decimal

from app.accounts.models import AccountStatus, AccountType, Compte
from app.accounts.schemas import AccountCreate
from app.core.pagination import PaginationParams
from app.users.models import User


class AccountService(ABC):

    @abstractmethod
    def create_account(self, current_user: User, data: AccountCreate) -> Compte: ...

    @abstractmethod
    def get_account(self, current_user: User, account_id: int) -> Compte: ...

    @abstractmethod
    def list_accounts(
        self, current_user: User, pagination: PaginationParams, q: str | None,
        type_compte: AccountType | None, statut: AccountStatus | None,
        sort_by: str, order: str,
    ) -> tuple[list[Compte], int]: ...

    @abstractmethod
    def set_status(self, current_user: User, account_id: int, statut: AccountStatus) -> Compte: ...


    @abstractmethod
    def get_visible_account_ids(self, current_user: User) -> list[int] | None: ...

    @abstractmethod
    def lock_account(self, account_id: int) -> Compte: ...

    @abstractmethod
    def ensure_active(self, compte: Compte) -> None: ...

    @abstractmethod
    def debit(self, compte: Compte, montant: Decimal) -> None: ...

    @abstractmethod
    def credit(self, compte: Compte, montant: Decimal) -> None: ...