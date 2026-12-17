from abc import ABC, abstractmethod

from app.affectations.models import Affectation
from app.core.pagination import PaginationParams
from app.users.models import User
from app.users.schemas import UserUpdate


class AffectationService(ABC):
    @abstractmethod
    def assign(self, client_id: int, manager_id: int) -> Affectation: ...

    @abstractmethod
    def is_manager_of(self, manager_id: int, client_id: int) -> bool: ...

    @abstractmethod
    def get_client_ids(self, manager_id: int) -> list[int]: ...

    @abstractmethod
    def list_clients(
        self, manager: User, pagination: PaginationParams,
        q: str | None, sort_by: str, order: str,
    ) -> tuple[list[User], int]: ...

    @abstractmethod
    def update_client(self, manager: User, client_id: int, data: UserUpdate) -> User: ...