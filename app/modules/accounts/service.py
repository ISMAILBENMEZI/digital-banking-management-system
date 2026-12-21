from abc import ABC, abstractmethod

from app.modules.accounts.models import Account , AccountStatus
from app.modules.accounts.schemas import AccountCreate


class AccountService(ABC):
    @abstractmethod
    def create_account(self, account_data: AccountCreate) -> Account:
        pass

    @abstractmethod
    def get_account_for_update(self, account_id: int) -> Account:
        pass

    @abstractmethod
    def get_account(self, account_id: int) -> Account:
        pass

    @abstractmethod
    def get_accounts_by_user_id(self, user_id: int) -> list[Account]:
        pass

    @abstractmethod
    def update_account_status(
        self,
        account_id: int,
        status: AccountStatus,
    ) -> Account:
        pass