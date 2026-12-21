from app.core.exceptions import UnauthorizedException


class InvalidCredentialsException(UnauthorizedException):
    code = "INVALID_CREDENTIALS"
    message = "Email ou mot de passe incorrect"


class MissingTokenException(UnauthorizedException):
    code = "TOKEN_MISSING"
    message = "Token d'authentification manquant"


class InvalidTokenException(UnauthorizedException):
    code = "TOKEN_INVALID"
    message = "Token invalide"


class ExpiredTokenException(UnauthorizedException):
    code = "TOKEN_EXPIRED"
    message = "Token expiré"


class WrongTokenTypeException(UnauthorizedException):
    code = "TOKEN_TYPE_INVALID"
    message = "Type de token incorrect pour cette opération"