import logging

import httpx

from app.assistant.exceptions import (
    LLMInvalidResponseException,
    LLMNotConfiguredException,
    LLMRateLimitException,
    LLMServiceUnavailableException,
    LLMTimeoutException,
)
from app.assistant.llm_client import LLMClient
from app.core.config import settings

logger = logging.getLogger(__name__)


class GeminiClient(LLMClient):
    def generate(self, system_prompt: str, user_message: str) -> str:
        if not settings.GEMINI_API_KEY:
            raise LLMNotConfiguredException()

        url = f"{settings.GEMINI_BASE_URL}/models/{settings.GEMINI_MODEL}:generateContent"
        payload = {
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "user", "parts": [{"text": user_message}]}],

            "generationConfig": {
                "temperature": settings.LLM_TEMPERATURE,
                "topP": settings.LLM_TOP_P,
                "maxOutputTokens": settings.LLM_MAX_TOKENS,
            },
        }
        headers = {"x-goog-api-key": settings.GEMINI_API_KEY}

        try:
            response = httpx.post(
                url, json=payload, headers=headers, timeout=settings.LLM_TIMEOUT_SECONDS
            )
        except httpx.TimeoutException:
            logger.error("Gemini : délai dépassé")
            raise LLMTimeoutException()
        except httpx.RequestError as exc:
            logger.error("Gemini : erreur réseau (%s)", type(exc).__name__)
            raise LLMServiceUnavailableException()

        if response.status_code == 429:
            logger.warning("Gemini : quota dépassé (429)")
            raise LLMRateLimitException()
        if response.status_code >= 400:
            logger.error("Gemini : HTTP %s - %s", response.status_code, response.text[:500])
            raise LLMServiceUnavailableException()

        return self._extract_text(response)

    @staticmethod
    def _extract_text(response: httpx.Response) -> str:
        try:
            data = response.json()
        except ValueError:
            raise LLMInvalidResponseException()

        candidates = data.get("candidates") or []
        if not candidates:
            reason = data.get("promptFeedback", {}).get("blockReason")
            logger.warning("Gemini : aucune réponse (blockReason=%s)", reason)
            raise LLMInvalidResponseException("La question n'a pas pu être traitée")

        parts = candidates[0].get("content", {}).get("parts", [])
        text = "".join(part.get("text", "") for part in parts).strip()
        if not text:
            logger.warning("Gemini : réponse vide (finishReason=%s)", candidates[0].get("finishReason"))
            raise LLMInvalidResponseException()
        return text