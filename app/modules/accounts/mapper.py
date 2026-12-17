from app.modules.accounts.models import Account
from app.modules.accounts.schemas import AccountResponse


def to_account_response(account: Account) -> AccountResponse:
    return AccountResponse.model_validate(account)

