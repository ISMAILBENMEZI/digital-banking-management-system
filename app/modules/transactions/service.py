from abc import ABC, abstractmethod

from app.modules.transactions.models import Transaction
from app.modules.transactions.schemas import (
    DepositCreate,
    WithdrawalCreate,
    TransferCreate,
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
