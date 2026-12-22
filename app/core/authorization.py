from app.modules.users.models import User, RoleName
from app.modules.auth.exceptions import InsufficientPermissionsException
from app.modules.assignments.service import AssignmentService


def check_user_access(
    current_user: User,
    target_user_id: int,
    assignment_service: AssignmentService,
) -> None:
    if current_user.role.name == RoleName.ADMIN:
        return

    if current_user.role.name == RoleName.CLIENT:
        if current_user.id == target_user_id:
            return
        raise InsufficientPermissionsException()

    if current_user.role.name == RoleName.GESTIONNAIRE:
        clients = assignment_service.get_manager_clients(
            current_user.id,
            search=None,
        )

        if any(client.id == target_user_id for client in clients):
            return

        raise InsufficientPermissionsException()
    raise InsufficientPermissionsException()


def check_account_access(
    current_user: User,
    account,
    assignment_service: AssignmentService,
) -> None:
    check_user_access(
        current_user=current_user,
        target_user_id=account.user_id,
        assignment_service=assignment_service,
    )
