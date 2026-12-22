from fastapi import APIRouter, Depends, status
from datetime import datetime
from decimal import Decimal

from fastapi import Query

from app.modules.transactions.schemas import (
    DepositCreate,
    WithdrawalCreate,
    TransferCreate,
    TransactionResponse,
    TransactionHistoryResponse,
)

from app.modules.transactions.service import TransactionService
from app.modules.transactions.dependencies import get_transaction_service

from app.modules.transactions.mapper import to_transaction_response
from app.modules.transactions.models import TransactionType
from app.modules.auth.dependencies import get_current_user, require_roles
from app.modules.users.models import RoleName


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/deposit",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(RoleName.CLIENT))],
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
    dependencies=[Depends(require_roles(RoleName.CLIENT))],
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
    dependencies=[Depends(require_roles(RoleName.CLIENT))],
)
def transfer(
    transfer_data: TransferCreate,
    transaction_service: TransactionService = Depends(get_transaction_service),
):
    transaction = transaction_service.transfer(transfer_data)
    return to_transaction_response(transaction)


@router.get(
    "/account/{account_id}/history",
    response_model=TransactionHistoryResponse,
    dependencies=[
        Depends(require_roles(RoleName.CLIENT, RoleName.ADMIN, RoleName.GESTIONNAIRE))
    ],
)
def get_account_transactions(
    account_id: int,
    transaction_type: TransactionType | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    min_amount: Decimal | None = Query(default=None, gt=0),
    max_amount: Decimal | None = Query(default=None, gt=0),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    transaction_service: TransactionService = Depends(get_transaction_service),
):
    return transaction_service.get_account_transactions(
        account_id=account_id,
        transaction_type=transaction_type,
        start_date=start_date,
        end_date=end_date,
        min_amount=min_amount,
        max_amount=max_amount,
        page=page,
        page_size=page_size,
    )
