import logging

from app.auth.exceptions import InvalidCredentialsException, InvalidTokenException
from app.auth.security import (
    ACCESS_TOKEN,
    REFRESH_TOKEN,
    create_token,
    decode_token,
    verify_password,
)
from app.auth.service import AuthService
from app.users.exceptions import UserBlockedException, UserNotFoundException
from app.users.models import UserStatus
from app.users.service import UserService

logger = logging.getLogger(__name__)


class AuthServiceImpl(AuthService):
    def __init__(self, user_service: UserService):
        self.user_service = user_service

    def login(self, email: str, password: str) -> tuple[str, str]:
        user = self.user_service.get_user_by_email(email)

        if (
            user is None
            or user.mot_de_passe_hash is None
            or not verify_password(password, user.mot_de_passe_hash)
        ):
            logger.warning("Échec de connexion pour %s", email)
            raise InvalidCredentialsException()

        if user.statut == UserStatus.BLOQUE:
            raise UserBlockedException()

        logger.info("Connexion réussie (user %s)", user.id)
        return create_token(user.id, ACCESS_TOKEN), create_token(user.id, REFRESH_TOKEN)

    def refresh(self, refresh_token: str) -> str:
        user_id = decode_token(refresh_token, REFRESH_TOKEN)

        try:
            user = self.user_service.get_user(user_id)
        except UserNotFoundException:
            raise InvalidTokenException("Utilisateur introuvable pour ce token")

        if user.statut == UserStatus.BLOQUE:
            raise UserBlockedException()

        return create_token(user.id, ACCESS_TOKEN)