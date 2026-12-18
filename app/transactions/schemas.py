from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field

from app.transactions.models import TransactionType


class OperationRequest(BaseModel):

    montant: Decimal = Field(gt=0, max_digits=15, decimal_places=2)  # strictement positif
    motif: str | None = Field(default=None, max_length=255)


class TransferRequest(BaseModel):
    id_compte_source: int
    id_compte_destination: int
    montant: Decimal = Field(gt=0, max_digits=15, decimal_places=2)
    motif: str | None = Field(default=None, max_length=255)


class TransactionFilters(BaseModel):

    account_id: int | None = None
    type: TransactionType | None = None
    date_min: date | None = None
    date_max: date | None = None
    montant_min: Decimal | None = Field(default=None, ge=0)
    montant_max: Decimal | None = Field(default=None, ge=0)
    sort_by: Literal["id", "date", "montant"] = "date"
    order: Literal["asc", "desc"] = "desc"


class TransactionResponse(BaseModel):
    id: int
    type: TransactionType
    montant: Decimal
    date: datetime
    motif: str | None
    id_compte: int | None = None                # dépôt / retrait
    id_compte_source: int | None = None         # virement
    id_compte_destination: int | None = None     # virement