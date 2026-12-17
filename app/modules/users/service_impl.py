from sqlalchemy.orm import Session

from app.modules.users.models import User
from app.modules.users.schemas import UserCreate
from app.modules.users.service import UserService
from app.modules.users.repository import UserRepository
from app.modules.users.exceptions import (
    UserAlreadyExistsException,
    RoleNotFoundException,
    UserNotFoundException,
)


class UserServiceImpl(UserService):
    def __init__(self, db: Session):
        self.db = db
        self.user_repository = UserRepository(db)

    def create_user(self, user_data: UserCreate) -> User:

        existing_user = self.user_repository.get_by_email(user_data.email)

        if existing_user:
            raise UserAlreadyExistsException()

        role = self.user_repository.get_role_by_id(user_data.role_id)

        if not role:
            raise RoleNotFoundException()

        user = User(
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            email=user_data.email,
            role_id=role.id,
        )

        try:
            created_user = self.user_repository.create(user)
            self.db.commit()
            return created_user

        except Exception:
            self.db.rollback()
            raise

    def get_user(self, user_id: int) -> User:
        user = self.user_repository.get_by_id(user_id)

        if not user:
            raise UserNotFoundException()

        return user

    def get_all_users(self) -> list[User]:
        pass

    def update_user(
        self,
        user_id,
        user_data,
    ) -> User:
        pass

    def block_user(self, user_id) -> User:
        pass

    def unblock_user(self, user_id) -> User:
        pass
