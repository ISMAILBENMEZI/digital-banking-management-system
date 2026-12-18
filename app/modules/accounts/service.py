from abc import ABC, abstractmethod

from app.modules.accounts.models import Account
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