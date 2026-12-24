from fastapi import APIRouter, Depends, status, Query
from datetime import datetime
from decimal import Decimal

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

from app.modules.accounts.service import AccountService
from app.modules.accounts.dependencies import get_account_service

from app.modules.assignments.service import AssignmentService
from app.modules.assignments.dependencies import get_assignment_service

from app.modules.auth.dependencies import get_current_user, require_roles
from app.modules.users.models import RoleName, User

from app.core.authorization import check_account_access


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
    current_user: User = Depends(get_current_user),
    transaction_service: TransactionService = Depends(get_transaction_service),
    account_service: AccountService = Depends(get_account_service),
    assignment_service: AssignmentService = Depends(get_assignment_service),
):
    account = account_service.get_account(deposit_data.account_id)
    check_account_access(
        current_user,
        account,
        assignment_service,
    )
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
    current_user: User = Depends(get_current_user),
    transaction_service: TransactionService = Depends(get_transaction_service),
    account_service: AccountService = Depends(get_account_service),
    assignment_service: AssignmentService = Depends(get_assignment_service),
):

    account = account_service.get_account(withdraw_data.account_id)
    check_account_access(
        current_user,
        account,
        assignment_service,
    )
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
    current_user: User = Depends(get_current_user),
    transaction_service: TransactionService = Depends(get_transaction_service),
    account_service: AccountService = Depends(get_account_service),
    assignment_service: AssignmentService = Depends(get_assignment_service),
):
    source_account = account_service.get_account(transfer_data.source_account_id)
    destination_account = account_service.get_account(
        transfer_data.destination_account_id
    )
    
    check_account_access(
        current_user,
        source_account,
        assignment_service,
    )

    check_account_access(
        current_user,
        destination_account,
        assignment_service,
    )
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
    current_user: User = Depends(get_current_user),
    transaction_service: TransactionService = Depends(get_transaction_service),
    account_service: AccountService = Depends(get_account_service),
    assignment_service: AssignmentService = Depends(get_assignment_service),
):

    account = account_service.get_account(account_id)

    check_account_access(
        current_user,
        account,
        assignment_service,
    )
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
