from dataclasses import dataclass
from decimal import Decimal

from app.accounts.models import AccountType


@dataclass(frozen=True)
class AccountRules:
    max_par_retrait: Decimal
    max_par_jour: Decimal



ACCOUNT_RULES: dict[AccountType, AccountRules] = {
    AccountType.COURANT: AccountRules(Decimal("2000"), Decimal("5000")),
    AccountType.EPARGNE: AccountRules(Decimal("500"), Decimal("1000")),
}