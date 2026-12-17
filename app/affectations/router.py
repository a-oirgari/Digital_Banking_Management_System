from typing import Literal

from fastapi import APIRouter

from app.affectations import mapper
from app.affectations.dependencies import AffectationServiceDep
from app.affectations.schemas import AffectationRequest, AffectationResponse
from app.core.pagination import Page, Pagination, build_page
from app.users import mapper as user_mapper
from app.users.dependencies import AdminOnly, ManagerOnly
from app.users.schemas import UserResponse, UserUpdate

router = APIRouter(tags=["Affectations"])


@router.put("/clients/{client_id}/gestionnaire", response_model=AffectationResponse)
def assign_client(
    client_id: int, data: AffectationRequest, admin: AdminOnly, service: AffectationServiceDep
):

    return mapper.to_response(service.assign(client_id, data.id_gestionnaire))


@router.get("/gestionnaires/me/clients", response_model=Page[UserResponse])
def my_clients(
    manager: ManagerOnly,
    service: AffectationServiceDep,
    pagination: Pagination,
    q: str | None = None,
    sort_by: Literal["id", "nom", "prenom", "email"] = "id",
    order: Literal["asc", "desc"] = "asc",
):

    users, total = service.list_clients(manager, pagination, q, sort_by, order)
    return build_page([user_mapper.to_response(u) for u in users], total, pagination)


@router.patch("/gestionnaires/me/clients/{client_id}", response_model=UserResponse)
def update_my_client(
    client_id: int, data: UserUpdate, manager: ManagerOnly, service: AffectationServiceDep
):
    return user_mapper.to_response(service.update_client(manager, client_id, data))