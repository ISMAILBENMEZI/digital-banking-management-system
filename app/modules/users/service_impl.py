from sqlalchemy.orm import Session
from app.core.security import hash_password
from app.modules.users.models import User, UserStatus
from app.modules.users.schemas import UserCreate, UserUpdate
from app.modules.users.service import UserService
from app.modules.users.repository import UserRepository
from app.modules.users.exceptions import (
    UserAlreadyExistsException,
    RoleNotFoundException,
    UserNotFoundException,
    UserEmailAlreadyExistsException,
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
            password_hash=hash_password(user_data.password),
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
        return self.user_repository.get_all()

    def update_user(
        self,
        user_id: int,
        user_data: UserUpdate,
    ) -> User:
        user = self.user_repository.get_by_id(user_id)
        if not user:
            return UserNotFoundException()
        update_date = user_data.model_dump(
            exclude_unset=True,
            exclude_none=True,
        )

        if "email" in update_date:
            existing_user = self.user_repository.get_by_email(update_date["email"])

            if existing_user and existing_user.id != user_id:
                raise UserEmailAlreadyExistsException()
        try:
            for field, value in update_date.items():
                setattr(user, field, value)
            self.db.commit()
            self.db.refresh(user)
            return user
        except Exception:
            self.db.rollback()
            raise

    def update_user_status(
        self,
        user_id: int,
        status: UserStatus,
    ) -> User:
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFoundException()
        try:
            user.status = status
            self.db.commit()
            self.db.rollback()
            return user
        except Exception:
            self.db.rollback()
            raise

    def block_user(self, user_id) -> User:
        pass

    def unblock_user(self, user_id) -> User:
        pass

    def get_user_by_email(self, email:str) -> User | None:
        return self.user_repository.get_by_email(email)

    
