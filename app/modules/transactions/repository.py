from datetime import datetime
from decimal import Decimal

from sqlalchemy import select, func, or_ , exists
from sqlalchemy.orm import Session

from app.modules.transactions.models import (
    Transaction,
    Deposit,
    Withdrawal,
    Transfer,
    TransactionType,
)


class TransactionRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, transaction_id: int) -> Transaction | None:
        return self.db.get(Transaction, transaction_id)

    def get_all(self) -> list[Transaction]:
        statement = select(Transaction).order_by(Transaction.transaction_date.desc())
        return list(self.db.scalars(statement).all())

    def create_transaction(self, transaction: Transaction) -> Transaction:
        self.db.add(transaction)
        self.db.flush()
        self.db.refresh(transaction)
        return transaction

    def create_deposit(self, deposit: Deposit) -> Deposit:
        self.db.add(deposit)
        self.db.flush()
        return deposit

    def create_withdrawal(self, withdrawal: Withdrawal) -> Withdrawal:
        self.db.add(withdrawal)
        self.db.flush()
        return withdrawal

    def create_transfer(self, transfer: Transfer) -> Transfer:
        self.db.add(transfer)
        self.db.flush()
        return transfer

    def get_daily_withdrawal_total(
        self,
        account_id: int,
        start_date: datetime,
        end_date: datetime,
    ) -> Decimal:

        statement = (
            select(func.coalesce(func.sum(Transaction.amount), 0))
            .join(
                Withdrawal,
                Withdrawal.transaction_id == Transaction.id,
            )
            .where(
                Withdrawal.account_id == account_id,
                Transaction.transaction_date >= start_date,
                Transaction.transaction_date < end_date,
            )
        )

        return Decimal(str(self.db.scalar(statement)))
