from app.core.exceptions import BusinessRuleException, ForbiddenException


class InvalidAssignmentException(BusinessRuleException):
    code = "INVALID_ASSIGNMENT"
    message = "Affectation invalide"


class NotMyClientException(ForbiddenException):
    code = "NOT_MY_CLIENT"
    message = "Ce client n'est pas affecté à vous"