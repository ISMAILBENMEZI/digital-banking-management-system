from fastapi import Depends

from app.modules.users.service import UserService
from app.modules.users.dependencies import get_user_service

from app.modules.auth.service import AuthService
from app.modules.auth.service_impl import AuthServiceImpl


def get_auth_service(
    user_service: UserService = Depends(get_user_service),
) -> AuthService:
    return AuthServiceImpl(user_service)
