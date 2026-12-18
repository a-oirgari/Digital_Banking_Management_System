from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.accounts.repository import AccountRepository
from app.accounts.service import AccountService
from app.accounts.service_impl import AccountServiceImpl
from app.affectations.dependencies import AffectationServiceDep
from app.core.database import get_db
from app.users.dependencies import UserServiceDep


def get_account_repository(db: Annotated[Session, Depends(get_db)]) -> AccountRepository:
    return AccountRepository(db)


def get_account_service(
    repo: Annotated[AccountRepository, Depends(get_account_repository)],
    user_service: UserServiceDep,
    affectation_service: AffectationServiceDep,
) -> AccountService:
    return AccountServiceImpl(repo, user_service, affectation_service)


AccountServiceDep = Annotated[AccountService, Depends(get_account_service)]