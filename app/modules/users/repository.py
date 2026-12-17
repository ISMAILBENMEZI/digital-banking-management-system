from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.users.models import User, Role


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int) -> User | None:
        return self.db.get(User, user_id)

    def get_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)
        return self.db.scalar(statement)

    def get_all(self) -> list[User]:
        statement = select(User)
        return list(self.db.scalars(statement).all())

    def create(self, user: User) -> User:
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)
        return user

    def get_role_by_id(self, role_id: int) -> Role | None:
        return self.db.get(Role, role_id)
