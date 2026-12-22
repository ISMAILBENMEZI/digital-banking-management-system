from fastapi import APIRouter, Depends, status

from app.modules.assignments.schemas import AssignmentCreate, AssignmentResponse
from app.modules.assignments.service import AssignmentService
from app.modules.assignments.dependencies import get_assignment_service
from app.modules.assignments.mapper import to_assignment_response
from app.modules.users.mapper import to_user_response , UserResponse
from app.modules.auth.dependencies import get_current_user , require_roles
from app.modules.auth.dependencies import get_current_user , require_roles
from app.modules.users.models import RoleName

router = APIRouter(
    prefix="/assignments",
    tags=["Assignments"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=AssignmentResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(RoleName.ADMIN))],
)
def create_assignment(
    assignment_data: AssignmentCreate,
    assignment_service: AssignmentService = Depends(get_assignment_service),
):
    assignment = assignment_service.create_assignment(assignment_data)
    return to_assignment_response(assignment)


@router.get(
    "/manager/{manager_id}/clients",
    response_model=list[UserResponse],
    dependencies=[Depends(require_roles(RoleName.GESTIONNAIRE)),]
)
def get_manager_clients(
    manager_id: int,
    search: str | None = None,
    assignment_service: AssignmentService = Depends(get_assignment_service),
):
    clients = assignment_service.get_manager_clients(
        manager_id,
        search,
    )

    return [to_user_response(client) for client in clients]
