from typing import Annotated

from fastapi import Depends

from app.assistant.gemini_client import GeminiClient
from app.assistant.llm_client import LLMClient
from app.assistant.service import AssistantService
from app.assistant.service_impl import AssistantServiceImpl


def get_llm_client() -> LLMClient:
    return GeminiClient()


LLMClientDep = Annotated[LLMClient, Depends(get_llm_client)]


def get_assistant_service(llm_client: LLMClientDep) -> AssistantService:
    return AssistantServiceImpl(llm_client)


AssistantServiceDep = Annotated[AssistantService, Depends(get_assistant_service)]