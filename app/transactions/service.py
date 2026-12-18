from abc import ABC, abstractmethod

from app.core.pagination import PaginationParams
from app.transactions.models import Transaction
from app.transactions.schemas import OperationRequest, TransactionFilters, TransferRequest
from app.users.models import User


class TransactionService(ABC):
    @abstractmethod
    def deposit(self, user: User, account_id: int, data: OperationRequest) -> Transaction:
        ...

    @abstractmethod
    def withdraw(self, user: User, account_id: int, data: OperationRequest) -> Transaction:
        ...

    @abstractmethod
    def transfer(self, user: User, data: TransferRequest) -> Transaction:
        ...

    @abstractmethod
    def list_transactions(
        self, user: User, pagination: PaginationParams, filters: TransactionFilters
    ) -> tuple[list[Transaction], int]:
        ...