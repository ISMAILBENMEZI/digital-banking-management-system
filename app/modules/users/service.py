from abc import ABC, abstractmethod

from app.modules.users.models import User , UserStatus
from app.modules.users.schemas import UserCreate, UserUpdate


class UserService(ABC):
    @abstractmethod
    def create_user(self, user_data: UserCreate) -> User:
        pass

    @abstractmethod
    def get_user(self, user_id: int) -> User:
        pass

    @abstractmethod
    def get_all_users(self) -> list[User]:
        pass

    @abstractmethod
    def update_user(
        self,
        user_id: int,
        user_data: UserUpdate,
    ) -> User:
        pass

    @abstractmethod
    def block_user(self, user_id: int) -> User:
        pass

    @abstractmethod
    def unblock_user(self, user_id: int) -> User:
        pass

    @abstractmethod
    def update_user_status(
        self,
        user_id: int,
        status: UserStatus,
    ) -> User:
        pass

    @abstractmethod
    def get_user_by_email(self , email:str)->User | None:
        pass