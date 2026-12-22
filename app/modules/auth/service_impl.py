from datetime import datetime, timedelta, timezone

import jwt

from app.core.config import settings
from app.core.security import verify_password
from app.modules.users.models import UserStatus
from app.modules.users.service import UserService

from app.modules.auth.service import AuthService
from app.modules.auth.schemas import (
    LoginRequest,
    TokenResponse,
    AccessTokenResponse,
)
from app.modules.auth.exceptions import (
    InvalidCredentialsException,
    InvalidTokenException,
    InvalidTokenTypeException,
    BlockedUserException,
)

from app.modules.users.models import User
from app.modules.users.exceptions import UserNotFoundException


class AuthServiceImpl(AuthService):
    def __init__(self, user_service: UserService):
        self.user_service = user_service

    def create_token(
        self,
        user_id: int,
        token_type: str,
        expires_delta: timedelta,
    ) -> str:
        now = datetime.now(timezone.utc)

        payload = {
            "sub": str(user_id),
            "type": token_type,
            "iat": now,
            "exp": now + expires_delta,
        }

        return jwt.encode(
            payload,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
        )

    def decoder_token(self, token: str, expected_type: str) -> dict:
        try:
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM],
                options={"require": ["sub", "type", "iat", "exp"]},
            )
        except jwt.InvalidTokenError:
            raise InvalidTokenTypeException()

        if payload.get("type") != expected_type:
            raise InvalidTokenException()

        return payload

    def create_access_token(self, user_id: int) -> str:
        return self.create_token(
            user_id=user_id,
            token_type="access",
            expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        )

    def create_refresh_token(self, user_id: int) -> str:
        return self.create_token(
            user_id=user_id,
            token_type="refresh",
            expires_delta=timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
        )

    def login(self, login_data: LoginRequest) -> TokenResponse:
        user = self.user_service.get_user_by_email(str(login_data.email))

        if (
            not user
            or not user.password_hash
            or not verify_password(
                login_data.password,
                user.password_hash,
            )
        ):
            raise InvalidCredentialsException()

        if user.status == UserStatus.BLOCKED:
            raise BlockedUserException()

        return TokenResponse(
            access_token=self.create_access_token(user.id),
            refresh_token=self.create_refresh_token(user.id),
        )

    def refresh(self, refresh_token: str) -> AccessTokenResponse:
        payload = self.decoder_token(
            refresh_token,
            expected_type="refresh",
        )

        user_id = int(payload["sub"])

        user = self.user_service.get_user(user_id)

        if user.status == UserStatus.BLOCKED:
            raise BlockedUserException()

        return AccessTokenResponse(access_token=self.create_access_token(user.id))

    def get_authenticated_user(self, access_token:str) -> User:
        payload = self.decoder_token(
            access_token,
            expected_type="access",
        )

        try:
            user_id = int(payload["sub"])
            user = self.user_service.get_user(user_id)

        except (ValueError , UserNotFoundException):
            raise InvalidTokenException()

        if user.status == UserStatus.BLOCKED:
            raise BlockedUserException()

        return user