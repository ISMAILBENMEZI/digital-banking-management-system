from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.accounts.models import Account


class AccountRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, account_id: int) -> Account | None:
        return self.db.get(Account, account_id)

    def get_by_number(self, account_number: str) -> Account | None:
        statement = select(Account).where(Account.account_number == account_number)
        return self.db.scalar(statement)

    def get_by_user_id(self, user_id: int) -> list[Account]:
        statement = select(Account).where(Account.user_id == user_id)
        return list(self.db.scalars(statement).all())

    def create(self, account: Account) -> Account:
        self.db.add(account)
        self.db.flush()
        self.db.refresh(account)
        return account
