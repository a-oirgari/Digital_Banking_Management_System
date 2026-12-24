from fastapi import APIRouter

from app.auth import mapper
from app.auth.dependencies import AuthServiceDep
from app.auth.schemas import (
    AccessTokenResponse,
    LoginRequest,
    RefreshRequest,
    TokenPairResponse,
)

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", response_model=TokenPairResponse)
def login(data: LoginRequest, service: AuthServiceDep):
    access_token, refresh_token = service.login(data.email, data.mot_de_passe)
    return mapper.to_token_pair(access_token, refresh_token)


@router.post("/refresh", response_model=AccessTokenResponse)
def refresh(data: RefreshRequest, service: AuthServiceDep):
    return mapper.to_access_token(service.refresh(data.refresh_token))