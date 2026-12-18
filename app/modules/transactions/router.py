from fastapi import APIRouter, Depends, status

from app.modules.transactions.schemas import (
    DepositCreate,
    WithdrawalCreate,
    TransferCreate,
    TransactionResponse,
)

from app.modules.transactions.service import TransactionService
from app.modules.transactions.dependencies import get_transaction_service

from app.modules.transactions.mapper import to_transaction_response


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"],
)


@router.post(
    "/deposit",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED,
)
def deposit(
    deposit_data: DepositCreate,
    transaction_service: TransactionService = Depends(get_transaction_service),
):
    transaction = transaction_service.deposit(deposit_data)
    return to_transaction_response(transaction)


@router.post(
    "/withdraw",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED,
)
def withdraw(
    withdraw_data: WithdrawalCreate,
    transaction_service: TransactionService = Depends(get_transaction_service),
):
    transaction = transaction_service.withdraw(withdraw_data)
    return to_transaction_response(transaction)


@router.post(
    "/transfer",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED,
)
def transfer(
    transfer_data: TransferCreate,
    transaction_service: TransactionService = Depends(get_transaction_service),
):
    transaction = transaction_service.transfer(transfer_data)
    return to_transaction_response(transaction)
