from typing import Literal

from fastapi import APIRouter, status

from app.accounts import mapper
from app.accounts.dependencies import AccountServiceDep
from app.accounts.models import AccountStatus, AccountType
from app.accounts.schemas import AccountCreate, AccountResponse
from app.core.pagination import Page, Pagination, build_page
from app.users.dependencies import CurrentUser, StaffOnly

router = APIRouter(prefix="/accounts", tags=["Accounts"])


@router.post("", response_model=AccountResponse, status_code=status.HTTP_201_CREATED)
def create_account(data: AccountCreate, staff: StaffOnly, service: AccountServiceDep):
    return mapper.to_response(service.create_account(staff, data))


@router.get("", response_model=Page[AccountResponse])
def list_accounts(
    current_user: CurrentUser,
    service: AccountServiceDep,
    pagination: Pagination,
    q: str | None = None,
    type_compte: AccountType | None = None,
    statut: AccountStatus | None = None,
    sort_by: Literal["id", "numero_compte", "solde", "date_ouverture"] = "id",
    order: Literal["asc", "desc"] = "asc",
):

    comptes, total = service.list_accounts(
        current_user, pagination, q, type_compte, statut, sort_by, order
    )
    return build_page([mapper.to_response(c) for c in comptes], total, pagination)


@router.get("/{account_id}", response_model=AccountResponse)
def get_account(account_id: int, current_user: CurrentUser, service: AccountServiceDep):
    return mapper.to_response(service.get_account(current_user, account_id))


@router.patch("/{account_id}/block", response_model=AccountResponse)
def block_account(account_id: int, staff: StaffOnly, service: AccountServiceDep):
    return mapper.to_response(service.set_status(staff, account_id, AccountStatus.BLOQUE))


@router.patch("/{account_id}/unblock", response_model=AccountResponse)
def unblock_account(account_id: int, staff: StaffOnly, service: AccountServiceDep):
    return mapper.to_response(service.set_status(staff, account_id, AccountStatus.ACTIF))