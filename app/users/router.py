from typing import Literal

from fastapi import APIRouter, status

from app.core.pagination import Page, Pagination, build_page
from app.users import mapper
from app.users.dependencies import AdminOnly, CurrentUser, UserServiceDep
from app.users.models import RoleName, UserStatus
from app.users.schemas import UserCreate, UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])



@router.get("/me", response_model=UserResponse)
def get_me(current_user: CurrentUser):
    return mapper.to_response(current_user)


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(data: UserCreate, admin: AdminOnly, service: UserServiceDep):
    return mapper.to_response(service.create_user(data))


@router.get("", response_model=Page[UserResponse])
def list_users(
    admin: AdminOnly,
    service: UserServiceDep,
    pagination: Pagination,
    q: str | None = None,
    role: RoleName | None = None,
    statut: UserStatus | None = None,
    sort_by: Literal["id", "nom", "prenom", "email"] = "id",
    order: Literal["asc", "desc"] = "asc",
):
    users, total = service.list_users(
        pagination, q=q, role=role, statut=statut, sort_by=sort_by, order=order
    )
    return build_page([mapper.to_response(u) for u in users], total, pagination)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, admin: AdminOnly, service: UserServiceDep):
    return mapper.to_response(service.get_user(user_id))


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, data: UserUpdate, admin: AdminOnly, service: UserServiceDep):
    return mapper.to_response(service.update_user(user_id, data))


@router.patch("/{user_id}/block", response_model=UserResponse)
def block_user(user_id: int, admin: AdminOnly, service: UserServiceDep):
    return mapper.to_response(service.set_status(user_id, UserStatus.BLOQUE))


@router.patch("/{user_id}/unblock", response_model=UserResponse)
def unblock_user(user_id: int, admin: AdminOnly, service: UserServiceDep):
    return mapper.to_response(service.set_status(user_id, UserStatus.ACTIF))