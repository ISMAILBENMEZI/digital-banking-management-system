from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.modules.users.service import UserService
from app.modules.users.dependencies import get_user_service
from app.modules.users.models import User, RoleName

from app.modules.auth.service import AuthService
from app.modules.auth.service_impl import AuthServiceImpl
from app.modules.auth.exceptions import (
    InvalidTokenException,
    InsufficientPermissionsException,
)


def get_auth_service(
    user_service: UserService = Depends(get_user_service),
) -> AuthService:
    return AuthServiceImpl(user_service)


bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None= Depends(
        bearer_scheme
    ),
    auth_service:AuthService = Depends(get_auth_service)
)-> User:
    if credentials is None:
        raise InvalidTokenException()
    return auth_service.get_authenticated_user(
        credentials.credentials
    )



def require_roles(*allowed_roles:RoleName):
    def role_checker(
        current_user:User = Depends(get_current_user),
    )->User:
        if current_user.role.name not in allowed_roles:
            raise InsufficientPermissionsException()

        return current_user
    return role_checker
