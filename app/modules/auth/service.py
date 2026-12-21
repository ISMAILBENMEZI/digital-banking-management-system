from abc import ABC, abstractmethod


from app.modules.auth.schemas import (
    LoginRequest,
    TokenResponse,
    AccessTokenResponse,
)


class AuthService(ABC):
    @abstractmethod
    def login(self, login_data:LoginRequest) -> TokenResponse:
        pass 

    @abstractmethod
    def refresh(self , refresh_token:str) ->AccessTokenResponse:
        pass 

    