from fastapi import APIRouter, Depends, status

from app.modules.assignments.schemas import AssignmentCreate, AssignmentResponse
from app.modules.assignments.service import AssignmentService
from app.modules.assignments.dependencies import get_assignment_service
from app.modules.assignments.mapper import to_assignment_response


router = APIRouter(
    prefix="/assignments",
    tags=["Assignments"],
)

@router.post(
    "/",
    response_model=AssignmentResponse,
    status_code=status.HTTP_201_CREATED,
)

def create_assignment(
    assignment_data : AssignmentCreate,
    assignment_service: AssignmentService = Depends(get_assignment_service),
):
    assignment = assignment_service.create_assignment(assignment_data)
    return to_assignment_response(assignment)