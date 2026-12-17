from abc import ABC, abstractmethod

from app.modules.assignments.models import Assignment
from app.modules.assignments.schemas import AssignmentCreate


class AssignmentService(ABC):
    @abstractmethod
    def create_assignment(
        self,
        assignment_data: AssignmentCreate,
    ) -> Assignment:
        pass
