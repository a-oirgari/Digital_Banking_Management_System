from app.core.exceptions import BusinessRuleException


class WithdrawalLimitExceededException(BusinessRuleException):
    code = "WITHDRAWAL_LIMIT_EXCEEDED"
    message = "Plafond de retrait par opération dépassé"


class DailyLimitExceededException(BusinessRuleException):
    code = "DAILY_LIMIT_EXCEEDED"
    message = "Plafond de retrait journalier dépassé"


class SameAccountTransferException(BusinessRuleException):
    code = "SAME_ACCOUNT_TRANSFER"
    message = "Les comptes source et destination doivent être différents"


class TransferNotAllowedException(BusinessRuleException):
    code = "TRANSFER_NOT_ALLOWED"
    message = "Un virement n'est possible qu'entre deux comptes du même client"