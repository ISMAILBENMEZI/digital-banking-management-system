from app.modules.transactions.models import Transaction
from app.modules.transactions.schemas import TransactionResponse


def to_transaction_response(transaction: Transaction) -> TransactionResponse:
    return TransactionResponse.model_validate(transaction)
