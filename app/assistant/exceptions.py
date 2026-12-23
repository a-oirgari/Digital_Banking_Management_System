from app.core.exceptions import DBMSException


class LLMException(DBMSException):
    status_code = 502
    code = "LLM_ERROR"
    message = "Erreur du service d'assistance"


class LLMNotConfiguredException(LLMException):
    status_code = 503
    code = "LLM_NOT_CONFIGURED"
    message = "L'assistant n'est pas configuré"


class LLMTimeoutException(LLMException):
    status_code = 504
    code = "LLM_TIMEOUT"
    message = "Le service d'IA n'a pas répondu à temps"


class LLMRateLimitException(LLMException):
    status_code = 429
    code = "LLM_RATE_LIMIT"
    message = "Trop de demandes envoyées à l'assistant, veuillez réessayer dans un instant"


class LLMServiceUnavailableException(LLMException):
    status_code = 502
    code = "LLM_UNAVAILABLE"
    message = "Le service d'IA est indisponible"


class LLMInvalidResponseException(LLMException):
    status_code = 502
    code = "LLM_INVALID_RESPONSE"
    message = "Réponse invalide du service d'IA"