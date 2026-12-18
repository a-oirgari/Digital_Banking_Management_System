from app.core.exceptions import (
    BusinessRuleException,
    ConflictException,
    ForbiddenException,
    NotFoundException,
)


class AccountNotFoundException(NotFoundException):
    code = "ACCOUNT_NOT_FOUND"
    message = "Compte introuvable"


class AccountAlreadyExistsException(ConflictException):
    code = "ACCOUNT_ALREADY_EXISTS"
    message = "Ce client possède déjà un compte de ce type"


class AccountAccessDeniedException(ForbiddenException):
    code = "ACCOUNT_ACCESS_DENIED"
    message = "Vous n'avez pas accès à ce compte"


class NotAClientException(BusinessRuleException):
    code = "NOT_A_CLIENT"
    message = "Seuls les clients peuvent avoir des comptes"


class AccountBlockedException(BusinessRuleException):
    code = "ACCOUNT_BLOCKED"
    message = "Le compte est bloqué"


class InsufficientFundsException(BusinessRuleException):
    code = "INSUFFICIENT_FUNDS"
    message = "Solde insuffisant (aucun découvert autorisé)"