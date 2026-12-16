from app.core.exceptions import (
    BusinessRuleException,
    ConflictException,
    ForbiddenException,
    NotFoundException,
)


class UserNotFoundException(NotFoundException):
    code = "USER_NOT_FOUND"
    message = "Utilisateur introuvable"


class EmailAlreadyUsedException(ConflictException):
    code = "EMAIL_ALREADY_USED"
    message = "Cet email est déjà utilisé"


class UserBlockedException(ForbiddenException):
    code = "USER_BLOCKED"
    message = "Utilisateur bloqué : aucune action autorisée"


class InvalidRoleException(BusinessRuleException):
    code = "INVALID_ROLE"
    message = "Seuls les rôles CLIENT et GESTIONNAIRE peuvent être créés"