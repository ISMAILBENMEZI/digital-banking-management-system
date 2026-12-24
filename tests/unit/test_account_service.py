from unittest.mock import MagicMock, patch

import pytest

from app.modules.accounts.service_impl import AccountServiceImpl
from app.modules.accounts.schemas import AccountCreate
from app.modules.accounts.models import AccountType
from app.modules.accounts.exceptions import AccountAlreadyExistsException

from app.modules.users.models import RoleName, UserStatus


def test_create_account_success():
    db = MagicMock()
    user_service = MagicMock()

    client = MagicMock()
    client.id = 1
    client.role.name = RoleName.CLIENT
    client.status = UserStatus.ACTIF

    user_service.get_user.return_value = client

    with patch(
        "app.modules.accounts.service_impl.AccountRepository"
    ) as repository_class:
        repository = repository_class.return_value

        repository.get_by_user_and_type.return_value = None
        repository.get_by_number.return_value = None

        def save_account(account):
            account.id = 1
            return account

        repository.create.side_effect = save_account

        service = AccountServiceImpl(db, user_service)

        account_data = AccountCreate(
            user_id=1,
            account_type=AccountType.CURRENT,
        )

        result = service.create_account(account_data)

        assert result.user_id == 1
        assert result.balance == 0
        assert result.account_type == AccountType.CURRENT

        repository.create.assert_called_once()
        db.commit.assert_called_once()


def test_create_account_duplicate_type():
    db = MagicMock()
    user_service = MagicMock()

    client = MagicMock()
    client.id = 1
    client.role.name = RoleName.CLIENT
    client.status = UserStatus.ACTIF

    user_service.get_user.return_value = client

    with patch(
        "app.modules.accounts.service_impl.AccountRepository"
    ) as repository_class:
        repository = repository_class.return_value
        repository.get_by_user_and_type.return_value = MagicMock()

        service = AccountServiceImpl(db, user_service)

        account_data = AccountCreate(
            user_id=1,
            account_type=AccountType.CURRENT,
        )

        with pytest.raises(AccountAlreadyExistsException):
            service.create_account(account_data)

            db.rollbaack.assert_called_once()
            db.commit.assert_not_called()
