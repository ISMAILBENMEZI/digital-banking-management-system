from datetime import datetime, time, timedelta
from decimal import Decimal

from sqlalchemy.orm import Session

from app.modules.accounts.models import AccountType, AccountStatus
from app.modules.accounts.service import AccountService

from app.modules.transactions.models import (
    Transaction,
    TransactionType,
    Deposit,
    Withdrawal,
    Transfer,
)

from app.modules.transactions.schemas import (
    DepositCreate,
    WithdrawalCreate,
    TransferCreate,
    TransactionHistoryResponse,
)

from app.modules.transactions.repository import TransactionRepository
from app.modules.transactions.service import TransactionService
from app.modules.transactions.mapper import to_transaction_response


from app.modules.transactions.exceptions import (
    BlockedAccountException,
    BlockedUserException,
    InsufficientBalanceException,
    WithdrawalLimitExceededException,
    InvalidTransferException,
    InvalidDateRangeException,
    InvalidAmountRangeException,
)

from app.modules.users.models import UserStatus


class TransactionServiceImpl(TransactionService):
    def __init__(
        self,
        db: Session,
        account_service: AccountService,
    ):
        self.db = db
        self.transaction_repository = TransactionRepository(db)
        self.account_service = account_service

    def deposit(self, deposit_data: DepositCreate) -> Transaction:

        account = self.account_service.get_account_for_update(deposit_data.account_id)

        self._check_account(account)

        try:
            account.balance += deposit_data.amount

            transaction = Transaction(
                transaction_type=TransactionType.DEPOSIT,
                amount=deposit_data.amount,
                description=deposit_data.description,
            )

            transaction = self.transaction_repository.create_transaction(
                transaction,
            )

            self.transaction_repository.create_deposit(
                Deposit(
                    transaction_id=transaction.id,
                    account_id=account.id,
                )
            )

            self.db.commit()
            self.db.refresh(transaction)

            return transaction

        except Exception:
            self.db.rollback()
            raise

    def withdraw(self, withdraw_data: WithdrawalCreate) -> Transaction:
        account = self.account_service.get_account_for_update(withdraw_data.account_id)

        self._check_account(account)

        if account.balance < withdraw_data.amount:
            raise InsufficientBalanceException()

        if account.account_type == AccountType.CURRENT:
            operation_limit = Decimal("2000.00")
            daily_limit = Decimal("5000.00")

        else:
            operation_limit = Decimal("500.00")
            daily_limit = Decimal("1000.00")

        if withdraw_data.amount > operation_limit:
            raise WithdrawalLimitExceededException(
                f"Maximum withdrawal per operation is {operation_limit} MAD."
            )

        now = datetime.now().astimezone()

        start_date = datetime.combine(
            now.date(),
            time.min,
            tzinfo=now.tzinfo,
        )

        end_date = start_date + timedelta(days=1)

        daily_total = self.transaction_repository.get_daily_withdrawal_total(
            account_id=account.id,
            start_date=start_date,
            end_date=end_date,
        )

        if daily_total + withdraw_data.amount > daily_limit:
            raise WithdrawalLimitExceededException(
                f"Daily withdrawal limit is {daily_limit} MAD."
            )

        try:
            account.balance -= withdraw_data.amount

            transaction = Transaction(
                transaction_type=TransactionType.WITHDRAWAL,
                amount=withdraw_data.amount,
                description=withdraw_data.description,
            )

            transaction = self.transaction_repository.create_transaction(
                transaction,
            )

            self.transaction_repository.create_withdrawal(
                Withdrawal(
                    transaction_id=transaction.id,
                    account_id=account.id,
                )
            )

            self.db.commit()
            self.db.refresh(transaction)

            return transaction

        except Exception:
            self.db.rollback()
            raise

    def transfer(self, transfer_data: TransferCreate) -> Transaction:

        source_id = transfer_data.source_account_id
        destination_id = transfer_data.destination_account_id

        if source_id == destination_id:
            raise InvalidTransferException(
                "Source and destination accounts must be different."
            )

        account_ids = sorted([source_id, destination_id])

        accounts = {
            account_id: self.account_service.get_account_for_update(account_id)
            for account_id in account_ids
        }

        source_account = accounts[source_id]
        destination_account = accounts[destination_id]

        self._check_account(source_account)
        self._check_account(destination_account)

        if source_account.user_id != destination_account.user_id:
            raise InvalidTransferException(
                "Transfers are only allowed between accounts of the same client."
            )

        if source_account.balance < transfer_data.amount:
            raise InsufficientBalanceException()

        try:
            source_account.balance -= transfer_data.amount
            destination_account.balance += transfer_data.amount

            transaction = Transaction(
                transaction_type=TransactionType.TRANSFER,
                amount=transfer_data.amount,
                description=transfer_data.description,
            )

            transaction = self.transaction_repository.create_transaction(transaction)

            self.transaction_repository.create_transfer(
                Transfer(
                    transaction_id=transaction.id,
                    source_account_id=source_account.id,
                    destination_account_id=destination_account.id,
                )
            )

            self.db.commit()
            self.db.refresh(transaction)

            return transaction
        except Exception:
            self.db.rollback()
            raise

    def _check_account(self, account):
        if account.status == AccountStatus.BLOCKED:
            raise BlockedAccountException()

        if account.user.status == UserStatus.BLOCKED:
            raise BlockedUserException()

    def get_account_transactions(
        self,
        account_id: int,
        transaction_type: TransactionType | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
        min_amount: Decimal | None = None,
        max_amount: Decimal | None = None,
        page: int = 1,
        page_size: int = 10,
    ) -> TransactionHistoryResponse:
        self.account_service.get_account(account_id)

        if start_date and end_date and start_date > end_date:
            raise InvalidDateRangeException()
        if (
            min_amount is not None
            and max_amount is not None
            and min_amount > max_amount
        ):
            raise InvalidDateRangeException()
        transactions, total = self.transaction_repository.get_account_transactions(
            account_id=account_id,
            transaction_type=transaction_type,
            start_date=start_date,
            end_date=end_date,
            min_amount=min_amount,
            max_amount=max_amount,
            page=page,
            page_size=page_size,
        )

        transaction_reponses = [
            to_transaction_response(transaction)
            for transaction in transactions
        ]

        return TransactionHistoryResponse(
            total=total,
            page=page,
            page_size=page_size,
            items=transaction_reponses,
        )

    
