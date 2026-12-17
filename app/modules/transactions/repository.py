from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.transactions.models import (
    Transaction,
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
