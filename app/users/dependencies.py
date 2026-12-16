from typing import Annotated

from fastapi import Depends
from fastapi.security import APIKeyHeader
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import ForbiddenException, UnauthorizedException
from app.users.exceptions import UserBlockedException, UserNotFoundException
from app.users.models import RoleName, User, UserStatus
from app.users.repository import UserRepository
from app.users.service import UserService
from app.users.service_impl import UserServiceImpl


def get_user_repository(db: Annotated[Session, Depends(get_db)]) -> UserRepository:
    return UserRepository(db)


def get_user_service(
    repo: Annotated[UserRepository, Depends(get_user_repository)],
) -> UserService:
    return UserServiceImpl(repo)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]


api_key_header = APIKeyHeader(name="X-User-Id", auto_error=False)


def get_current_user(
    raw_id: Annotated[str | None, Depends(api_key_header)],
    service: UserServiceDep,
) -> User:
    if raw_id is None or not raw_id.isdigit():
        raise UnauthorizedException("Header X-User-Id manquant ou invalide")
    try:
        user = service.get_user(int(raw_id))
    except UserNotFoundException:
        raise UnauthorizedException("Utilisateur inconnu")
    if user.statut == UserStatus.BLOQUE:
        raise UserBlockedException()
    return user


def require_roles(*roles: RoleName):
    def checker(user: Annotated[User, Depends(get_current_user)]) -> User:
        if user.role.nom not in roles:
            raise ForbiddenException("Votre rôle ne permet pas cette action")
        return user

    return checker


CurrentUser = Annotated[User, Depends(get_current_user)]
AdminOnly = Annotated[User, Depends(require_roles(RoleName.ADMIN))]
ClientOnly = Annotated[User, Depends(require_roles(RoleName.CLIENT))]
ManagerOnly = Annotated[User, Depends(require_roles(RoleName.GESTIONNAIRE))]
StaffOnly = Annotated[User, Depends(require_roles(RoleName.GESTIONNAIRE, RoleName.ADMIN))]