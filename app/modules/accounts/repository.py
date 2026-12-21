from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.accounts.models import Account, AccountType


class AccountRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, account_id: int) -> Account | None:
        return self.db.get(Account, account_id)

    def get_by_number(self, account_number: str) -> Account | None:
        statement = select(Account).where(Account.account_number == account_number)
        return self.db.scalar(statement)

    def get_by_user_and_type(
        self,
        user_id: int,
        account_type: AccountType,
    ) -> Account | None:
        statement = select(Account).where(
            Account.user_id == user_id,
            Account.account_type == account_type,
        )
        return self.db.scalar(statement)

    def get_by_id_for_update(self, account_id: int) -> Account | None:
        statement = (
            select(Account)
            .where(Account.id == account_id)
            .with_for_update()
        )
        return self.db.scalar(statement)

    def create(self, account: Account) -> Account:
        self.db.add(account)
        self.db.flush()
        self.db.refresh(account)
        return account

    def get_all_by_user_id(self , user_id:int) -> list[Account]:
        return(
            self.db.query(Account)
            .filter(Account.user_id == user_id)
            .order_by(Account.opening_date.desc())
            .all()
        )