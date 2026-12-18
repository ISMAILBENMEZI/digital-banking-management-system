from fastapi import APIRouter, Depends, status

from app.modules.accounts.schemas import AccountCreate, AccountResponse
from app.modules.accounts.service import AccountService
from app.modules.accounts.dependencies import get_account_service
from app.modules.accounts.mapper import to_account_response


router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"],
)


@router.post(
    "/",
    response_model=AccountResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_account(
    account_data: AccountCreate,
    account_service: AccountService = Depends(get_account_service),
):
    account = account_service.create_account(account_data)

    return to_account_response(account)
