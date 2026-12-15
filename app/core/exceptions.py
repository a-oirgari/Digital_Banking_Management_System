class DBMSException(Exception):

    status_code: int = 500
    code: str = "INTERNAL_ERROR"
    message: str = "Une erreur est survenue"

    def __init__(self, message: str | None = None):
        if message:
            self.message = message
        super().__init__(self.message)


class NotFoundException(DBMSException):
    status_code = 404
    code = "NOT_FOUND"
    message = "Ressource introuvable"


class ConflictException(DBMSException):
    status_code = 409
    code = "CONFLICT"
    message = "Conflit avec l'état actuel de la ressource"


class UnauthorizedException(DBMSException):
    status_code = 401
    code = "UNAUTHORIZED"
    message = "Authentification requise"


class ForbiddenException(DBMSException):
    status_code = 403
    code = "FORBIDDEN"
    message = "Accès refusé"


class BusinessRuleException(DBMSException):
    status_code = 422
    code = "BUSINESS_RULE_VIOLATION"
    message = "Règle métier non respectée"