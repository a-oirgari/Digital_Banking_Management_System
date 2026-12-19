from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.accounts.dependencies import AccountServiceDep
from app.core.database import get_db
from app.transactions.repository import TransactionRepository
from app.transactions.service import TransactionService
from app.transactions.service_impl import TransactionServiceImpl


def get_transaction_repository(db: Annotated[Session, Depends(get_db)]) -> TransactionRepository:
    return TransactionRepository(db)


def get_transaction_service(
    repo: Annotated[TransactionRepository, Depends(get_transaction_repository)],
    account_service: AccountServiceDep,
) -> TransactionService:
    return TransactionServiceImpl(repo, account_service)


TransactionServiceDep = Annotated[TransactionService, Depends(get_transaction_service)]