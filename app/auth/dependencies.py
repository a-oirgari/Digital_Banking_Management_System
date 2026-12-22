from typing import Annotated

from fastapi import Depends

from app.auth.service import AuthService
from app.auth.service_impl import AuthServiceImpl
from app.users.dependencies import UserServiceDep


def get_auth_service(user_service: UserServiceDep) -> AuthService:
    return AuthServiceImpl(user_service)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]