from abc import ABC, abstractmethod

from app.users.models import User


class AssistantService(ABC):
    @abstractmethod
    def ask(self, user: User, question: str) -> str:
        ...