from typing import Annotated

from fastapi import APIRouter, Query, status

from app.core.pagination import Page, Pagination, build_page
from app.transactions import mapper
from app.transactions.dependencies import TransactionServiceDep
from app.transactions.schemas import (
    OperationRequest,
    TransactionFilters,
    TransactionResponse,
    TransferRequest,
)
from app.users.dependencies import ClientOnly, CurrentUser

router = APIRouter(tags=["Transactions"])


@router.post(
    "/accounts/{account_id}/deposits",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED,
)
def deposit(account_id: int, data: OperationRequest, client: ClientOnly,
            service: TransactionServiceDep):
    return mapper.to_response(service.deposit(client, account_id, data))


@router.post(
    "/accounts/{account_id}/withdrawals",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED,
)
def withdraw(account_id: int, data: OperationRequest, client: ClientOnly,
             service: TransactionServiceDep):
    return mapper.to_response(service.withdraw(client, account_id, data))


@router.post("/transfers", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
def transfer(data: TransferRequest, client: ClientOnly, service: TransactionServiceDep):
    return mapper.to_response(service.transfer(client, data))


@router.get("/transactions", response_model=Page[TransactionResponse])
def list_transactions(
    current_user: CurrentUser,
    service: TransactionServiceDep,
    pagination: Pagination,
    filters: Annotated[TransactionFilters, Query()],
):

    txs, total = service.list_transactions(current_user, pagination, filters)
    return build_page([mapper.to_response(t) for t in txs], total, pagination)