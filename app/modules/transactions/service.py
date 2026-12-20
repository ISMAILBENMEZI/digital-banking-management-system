from abc import ABC, abstractmethod
from datetime import datetime
from decimal import Decimal

from app.modules.transactions.models import Transaction
from app.modules.transactions.models import Transaction, TransactionType

from app.modules.transactions.schemas import (
    DepositCreate,
    WithdrawalCreate,
    TransferCreate,
    TransactionHistoryResponse,
)


class TransactionService(ABC):
    @abstractmethod
    def deposit(self, deposit_data: DepositCreate) -> Transaction:
        pass

    @abstractmethod
    def withdraw(self, withdraw_data: WithdrawalCreate) -> Transaction:
        pass

    @abstractmethod
    def transfer(self, transfer_data: TransferCreate) -> Transaction:
        pass

    @abstractmethod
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
        pass
