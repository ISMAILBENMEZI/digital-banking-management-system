from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.modules.users.dependencies import get_user_service
from app.modules.users.service import UserService

from app.modules.assignments.service import AssignmentService
from app.modules.assignments.service_impl import AssignmentServiceImpl


def get_assignment_service(
    db: Session = Depends(get_db),
    user_service : UserService = Depends(get_user_service),
) -> AssignmentService:
    return AssignmentServiceImpl(
        db = db,
        user_service = user_service,
    )