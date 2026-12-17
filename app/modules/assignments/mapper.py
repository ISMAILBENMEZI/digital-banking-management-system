from app.modules.assignments.models import Assignment
from app.modules.assignments.schemas import AssignmentResponse


def to_assignment_response(assignment:Assignment) -> AssignmentResponse:
    return AssignmentResponse.model_validate(assignment)