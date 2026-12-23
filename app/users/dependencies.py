from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.auth.exceptions import InvalidTokenException, MissingTokenException  # NOUVEAU
from app.auth.security import ACCESS_TOKEN, decode_token                       # NOUVEAU
from app.core.database import get_db
from app.core.exceptions import ForbiddenException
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


bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)],
    service: UserServiceDep,
) -> User:
    if credentials is None:
        raise MissingTokenException()


    user_id = decode_token(credentials.credentials, ACCESS_TOKEN)

    try:
        user = service.get_user(user_id)
    except UserNotFoundException:
        raise InvalidTokenException("Utilisateur introuvable pour ce token")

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