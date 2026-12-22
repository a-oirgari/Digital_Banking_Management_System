from abc import ABC, abstractmethod


class AuthService(ABC):
    @abstractmethod
    def login(self, email: str, password: str) -> tuple[str, str]:
        ...

    @abstractmethod
    def refresh(self, refresh_token: str) -> str:
        ...