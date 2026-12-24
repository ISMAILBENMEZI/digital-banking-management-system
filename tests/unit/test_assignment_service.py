from unittest.mock import MagicMock, patch

import pytest

from app.modules.assignments.service_impl import AssignmentServiceImpl
from app.modules.assignments.schemas import AssignmentCreate
from app.modules.assignments.exceptions import InvalidClientException

from app.modules.users.models import RoleName, UserStatus


def test_create_assignment_success():
    db = MagicMock()
    user_service = MagicMock()

    client = MagicMock()
    client.id = 1
    client.role.name = RoleName.CLIENT

    manager = MagicMock()
    manager.id = 2
    manager.role.name = RoleName.GESTIONNAIRE
    manager.status = UserStatus.ACTIF

    user_service.get_user.side_effect = [client, manager]

    with patch(
        "app.modules.assignments.service_impl.AssignmentRepository"
    ) as repository_class:
        repository = repository_class.return_value
        repository.get_by_client_id.return_value = None

        def save_assignment(assignment):
            assignment.id = 1
            return assignment

        repository.create.side_effect = save_assignment

        service = AssignmentServiceImpl(db, user_service)

        assignment_data = AssignmentCreate(
            client_id=1,
            manager_id=2,
        )

        result = service.create_assignment(assignment_data)

        assert result.client_id == 1
        assert result.manager_id == 2

        repository.create.assert_called_once()
        db.commit.assert_called_once()
        db.rollback.assert_not_called()


def test_create_assignment_invalid_client():
    db = MagicMock()
    user_service = MagicMock()

    user = MagicMock()
    user.id = 1
    user.role.name = RoleName.ADMIN

    user_service.get_user.return_value = user

    with patch("app.modules.assignments.service_impl.AssignmentRepository"):
        service = AssignmentServiceImpl(db, user_service)

        assignment_data = AssignmentCreate(
            client_id=1,
            manager_id=2,
        )

        with pytest.raises(InvalidClientException):
            service.create_assignment(assignment_data)

        # db.rollback.assert_called_once()
        db.commit.assert_not_called()
