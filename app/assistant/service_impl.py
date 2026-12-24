import logging

from app.assistant.llm_client import LLMClient
from app.assistant.prompts import build_system_prompt
from app.assistant.service import AssistantService
from app.users.models import User

logger = logging.getLogger(__name__)


class AssistantServiceImpl(AssistantService):
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def ask(self, user: User, question: str) -> str:
        logger.info("Question à l'assistant (user %s, %d caractères)", user.id, len(question))
        return self.llm_client.generate(build_system_prompt(), question.strip())