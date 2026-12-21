from abc import ABC, abstractmethod

from app.core.pagination import PaginationParams
from app.users.models import RoleName, User, UserStatus
from app.users.schemas import UserCreate, UserUpdate


class UserService(ABC):
    @abstractmethod
    def get_user(self, user_id: int) -> User:
        ...

    @abstractmethod
    def create_user(self, data: UserCreate) -> User:
        ...

    @abstractmethod
    def update_user(self, user_id: int, data: UserUpdate) -> User:
        ...

    @abstractmethod
    def set_status(self, user_id: int, statut: UserStatus) -> User:
        ...

    @abstractmethod
    def list_users(
        self,
        pagination: PaginationParams,
        q: str | None = None,
        role: RoleName | None = None,
        statut: UserStatus | None = None,
        ids: list[int] | None = None,
        sort_by: str = "id",
        order: str = "asc",
    ) -> tuple[list[User], int]: ...

    @abstractmethod
    def get_user_by_email(self, email: str) -> User | None: ...