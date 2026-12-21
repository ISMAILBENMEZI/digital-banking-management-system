from sqlalchemy.orm import Session

from app.modules.assignments.models import Assignment
from app.modules.assignments.schemas import AssignmentCreate
from app.modules.assignments.repository import AssignmentRepository
from app.modules.assignments.service import AssignmentService
from app.modules.assignments.exceptions import (
    InvalidClientException,
    InvalidManagerException,
    ManagerBlockedException,
    ClientAlreadyAssignedException,
)

from app.modules.users.service import UserService
from app.modules.users.models import RoleName, UserStatus , User
from app.core.exceptions import DBMSException

class AssignmentServiceImpl(AssignmentService):
    def __init__(self, db: Session, user_service: UserService):
        self.db = db
        self.assignment_repository = AssignmentRepository(db)
        self.user_service = user_service

    def create_assignment(
        self,
        assignment_data: AssignmentCreate,
    ) -> Assignment:

        client = self.user_service.get_user(assignment_data.client_id)
        manager = self.user_service.get_user(assignment_data.manager_id)

        if client.role.name != RoleName.CLIENT:
            raise InvalidClientException()

        if manager.role.name != RoleName.GESTIONNAIRE:
            raise InvalidManagerException()

        if manager.status == UserStatus.BLOCKED:
            raise ManagerBlockedException()

        existing_assignment = self.assignment_repository.get_by_client_id(client.id)

        if existing_assignment:
            raise ClientAlreadyAssignedException()

        assignment = Assignment(
            client_id=client.id,
            manager_id=manager.id,
        )

        try:
            created_assignment = self.assignment_repository.create(assignment)
            self.db.commit()
            return created_assignment

        except Exception:
            self.db.rollback()
            raise

    def get_manager_clients(
    self,
    manager_id: int,
    search: str | None = None,
        ) -> list[User]:

        manager = self.user_service.get_user(manager_id)

        if manager.role.name != RoleName.GESTIONNAIRE:
            raise DBMSException("User is not a manager.", 403)

        if manager.status == UserStatus.BLOCKED:
            raise DBMSException("Manager is blocked.", 403)

        assignments = self.assignment_repository.get_by_manager_id(manager_id)

        clients = [assignment.client for assignment in assignments]

        if search:
            search = search.strip().lower()

            clients = [
                client for client in clients
                if search in client.first_name.lower()
                or search in client.last_name.lower()
                or search in client.email.lower()
            ]

        return clients