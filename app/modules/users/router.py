from fastapi import APIRouter, Depends, status

from app.modules.users.schemas import (
    UserCreate,
    UserResponse,
    UserUpdate,
    UserStatusUpdate,
)
from app.modules.users.service import UserService
from app.modules.users.dependencies import get_user_service
from app.modules.users.mapper import to_user_response
from app.modules.auth.dependencies import get_current_user, require_roles
from app.modules.users.models import RoleName


router = APIRouter(
    prefix="/users",
    tags=["Users"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(RoleName.ADMIN))],
)
def create_user(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service),
):
    user = user_service.create_user(user_data)
    return to_user_response(user)


@router.get(
    "/",
    response_model=list[UserResponse],
    dependencies=[Depends(require_roles(RoleName.ADMIN))],
)
def get_users(
    user_service: UserService = Depends(get_user_service),
):
    users = user_service.get_all_users()

    return [to_user_response(user) for user in users]


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    dependencies=[Depends(require_roles(RoleName.ADMIN))],
)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    user_service: UserService = Depends(get_user_service),
):
    user = user_service.update_user(user_id, user_data)
    return to_user_response(user)


@router.patch(
    "/{user_id}/status",
    response_model=UserResponse,
    dependencies=[Depends(require_roles(RoleName.ADMIN))]
)
def update_user_status(
    user_id: int,
    status_data: UserStatusUpdate,
    user_service: UserService = Depends(get_user_service),
):
    user = user_service.update_user_status(
        user_id,
        status_data.status,
    )

    return to_user_response(user)
