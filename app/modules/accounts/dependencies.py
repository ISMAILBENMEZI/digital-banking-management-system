from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.modules.users.dependencies import get_user_service
from app.modules.users.service import UserService

from app.modules.accounts.service import AccountService
from app.modules.accounts.service_impl import AccountServiceImpl


def get_account_service(
    db: Session = Depends(get_db),
    user_service: UserService = Depends(get_user_service),
) -> AccountService:
    return AccountServiceImpl(
        db=db,
        user_service=user_service,
    )
