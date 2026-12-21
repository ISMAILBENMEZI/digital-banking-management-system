from abc import ABC, abstractmethod

from app.modules.assignments.models import Assignment , User
from app.modules.assignments.schemas import AssignmentCreate


class AssignmentService(ABC):
    @abstractmethod
    def create_assignment(
        self,
        assignment_data: AssignmentCreate,
    ) -> Assignment:
        pass

    @abstractmethod
    def get_manager_clients(
        self,
        manager_id: int,
        search: str | None = None,
    ) -> list[User]:
        pass

    