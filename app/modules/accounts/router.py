from fastapi import APIRouter, Depends, status

from app.modules.accounts.schemas import (
    AccountCreate,
    AccountResponse,
    AccountStatusUpdate,
)
from app.modules.accounts.service import AccountService
from app.modules.accounts.dependencies import get_account_service
from app.modules.accounts.mapper import to_account_response

from app.modules.assignments.service import AssignmentService
from app.modules.assignments.dependencies import get_assignment_service

from app.modules.auth.dependencies import get_current_user, require_roles
from app.modules.users.models import RoleName, User

from app.core.authorization import (
    check_user_access,
    check_account_access,
)


router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=AccountResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(RoleName.GESTIONNAIRE))],
)
def create_account(
    account_data: AccountCreate,
    account_service: AccountService = Depends(get_account_service),
):
    account = account_service.create_account(account_data)
    return to_account_response(account)


@router.get(
    "/user/{user_id}",
    response_model=list[AccountResponse],
    dependencies=[
        Depends(
            require_roles(
                RoleName.CLIENT,
                RoleName.ADMIN,
                RoleName.GESTIONNAIRE,
            )
        )
    ],
)
def get_user_accounts(
    user_id: int,
    current_user: User = Depends(get_current_user),
    account_service: AccountService = Depends(get_account_service),
    assignment_service: AssignmentService = Depends(get_assignment_service),
):
    check_user_access(
        current_user,
        user_id,
        assignment_service,
    )

    accounts = account_service.get_accounts_by_user_id(user_id)

    return [to_account_response(account) for account in accounts]


@router.get(
    "/{account_id}",
    response_model=AccountResponse,
    dependencies=[
        Depends(
            require_roles(
                RoleName.CLIENT,
                RoleName.ADMIN,
                RoleName.GESTIONNAIRE,
            )
        )
    ],
)
def get_account(
    account_id: int,
    current_user: User = Depends(get_current_user),
    account_service: AccountService = Depends(get_account_service),
    assignment_service: AssignmentService = Depends(get_assignment_service),
):
    account = account_service.get_account(account_id)

    check_account_access(
        current_user,
        account,
        assignment_service,
    )

    return to_account_response(account)


@router.patch(
    "/{account_id}/status",
    response_model=AccountResponse,
    dependencies=[Depends(require_roles(RoleName.GESTIONNAIRE))],
)
def update_account_status(
    account_id: int,
    status_data: AccountStatusUpdate,
    account_service: AccountService = Depends(get_account_service),
):
    account = account_service.update_account_status(
        account_id,
        status_data.status,
    )

    return to_account_response(account)
