from fastapi import APIRouter, Depends

from app.modules.auth.schemas import (
    LoginRequest,
    RefreshRequest,
    TokenResponse,
    AccessTokenResponse,
)
from app.modules.auth.service import AuthService
from app.modules.auth.dependencies import get_auth_service


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/login",
    response_model=TokenResponse,
)
def login(
    login_data: LoginRequest, auth_service: AuthService = Depends(get_auth_service)
):
    return auth_service.login(login_data)


@router.post("/refresh", response_model=AccessTokenResponse)
def refresh(
    refresh_data: RefreshRequest,
    auth_service: AuthService = Depends(get_auth_service),
):
    return auth_service.refresh(refresh_data.refresh_token)
