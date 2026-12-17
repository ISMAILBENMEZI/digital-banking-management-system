from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.modules.accounts.models import AccountType


class AccountCreate(BaseModel):
    user_id: int
    account_type: AccountType


class AccountUpdate(BaseModel):
    status: str


class AccountResponse(BaseModel):
    id: int
    account_number: str
    balance: Decimal
    account_type: AccountType
    status: str
    opening_date: datetime
    user_id: int

    model_config = ConfigDict(from_attributes=True)
