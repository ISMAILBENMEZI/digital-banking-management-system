from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.modules.accounts.models import AccountType, AccountStatus


class AccountCreate(BaseModel):
    user_id: int = Field(gt=0)
    account_type: AccountType


class AccountUpdate(BaseModel):
    status: str


class AccountResponse(BaseModel):
    id: int
    account_number: str
    balance: Decimal
    account_type: AccountType
    status: AccountStatus
    opening_date: object
    user_id: int

    model_config = ConfigDict(from_attributes=True)

class AccountStatusUpdate(BaseModel):
    status: AccountStatus
