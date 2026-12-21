import secrets

from sqlalchemy.orm import Session

from app.modules.accounts.models import Account, AccountType , AccountStatus
from app.modules.accounts.schemas import AccountCreate
from app.modules.accounts.repository import AccountRepository
from app.modules.accounts.service import AccountService

from app.modules.accounts.exceptions import (
    InvalidAccountOwnerException,
    BlockedClientException,
    AccountAlreadyExistsException,
    AccountNotFoundException,
)

from app.modules.users.service import UserService
from app.modules.users.models import RoleName, UserStatus


class AccountServiceImpl(AccountService):
    def __init__(self, db: Session, user_service: UserService):
        self.db = db
        self.account_repository = AccountRepository(db)
        self.user_service = user_service

    def create_account(self, account_data: AccountCreate) -> Account:
        client = self.user_service.get_user(account_data.user_id)

        if client.role.name != RoleName.CLIENT:
            raise InvalidAccountOwnerException()

        if client.status == UserStatus.BLOCKED:
            raise BlockedClientException()

        existing_account = self.account_repository.get_by_user_and_type(
            client.id,
            account_data.account_type,
        )

        if existing_account:
            raise AccountAlreadyExistsException()

        account_number = self._generate_account_number()

        account = Account(
            account_number=account_number,
            balance=0,
            account_type=account_data.account_type,
            user_id=client.id,
        )

        try:
            create_account = self.account_repository.create(account)
            self.db.commit()
            return create_account
        except Exception:
            self.db.rollback()
            raise

    def _generate_account_number(self) -> str:
        while True:
            account_number = f"FB{secrets.token_hex(6).upper()}"

            existing_account = self.account_repository.get_by_number(
                account_number,
            )

            if not existing_account:
                return account_number

    def get_account_for_update(self, account_id: int) -> Account:
        account = self.account_repository.get_by_id_for_update(account_id)

        if not account:
            raise AccountNotFoundException()

        return account

    def get_account(self, account_id: int) -> Account:
        account = self.account_repository.get_by_id(account_id)

        if not account:
            raise AccountNotFoundException()

        return account 

    def get_accounts_by_user_id(self, user_id:int) ->list[Account]:
        self.user_service.get_user(user_id)
        return self.account_repository.get_all_by_user_id(user_id)
    def update_account_status(self, account_id:int, status:AccountStatus)->Account:
        account = self.account_repository.get_by_id(account_id)

        if not account:
            raise AccountNotFoundException()

        try:
            account.status = status

            self.db.commit()
            self.db.refresh(account)

            return account 
        except Exception:
            self.db.rollback()
            raise 

        


    
