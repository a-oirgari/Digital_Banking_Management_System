from app.auth.schemas import AccessTokenResponse, TokenPairResponse


def to_token_pair(access_token: str, refresh_token: str) -> TokenPairResponse:
    return TokenPairResponse(access_token=access_token, refresh_token=refresh_token)


def to_access_token(access_token: str) -> AccessTokenResponse:
    return AccessTokenResponse(access_token=access_token)