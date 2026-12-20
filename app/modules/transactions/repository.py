from datetime import datetime
from decimal import Decimal

from sqlalchemy import select, func, or_, exists
from sqlalchemy.orm import Session

from app.modules.transactions.models import (
    Transaction,
    TransactionType,
    Deposit,
    Withdrawal,
    Transfer,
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
    ) -> tuple[list[Transaction], int]:
        account_filter = or_(
            exists().where(
                Deposit.transaction_id == Transaction.id,
                Deposit.account_id == account_id,
            ),
            exists().where(
                Withdrawal.transaction_id == Transaction.id,
                Withdrawal.account_id == account_id,
            ),
            exists().where(
                Transfer.transaction_id == Transaction.id,
                or_(
                    Transfer.source_account_id == account_id,
                    Transfer.destination_account_id == account_id,
                ),
            ),
        )

        conditions = [account_filter]

        if transaction_type is not None:
            conditions.append(
                Transaction.transaction_type == transaction_type
            )

        if start_date is not None:
            conditions.append(
                Transaction.transaction_date >= start_date
            )

        if end_date is not None:
            conditions.append(
                Transaction.transaction_date <= end_date
            )

        if min_amount is not None:
            conditions.append(
                Transaction.amount >= min_amount
            )

        if max_amount is not None:
            conditions.append(
                Transaction.amount <= max_amount
            )

        count_statment = (
            select(func.count(Transaction.id))
            .where(*conditions)
        )

        total = self.db.scalar(count_statment) or 0

        statement = (
            select(Transaction)
            .where(*conditions)
            .order_by(Transaction.transaction_date.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )

        transactions = list(self.db.scalars(statement).all())

        return transactions , total 


    

