from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel

from app.accounts.models import AccountStatus, AccountType


class AccountCreate(BaseModel):
    id_user: int
    type_compte: AccountType


class AccountResponse(BaseModel):
    id: int
    numero_compte: str
    solde: Decimal
    type_compte: AccountType
    statut: AccountStatus
    date_ouverture: datetime
    id_user: int