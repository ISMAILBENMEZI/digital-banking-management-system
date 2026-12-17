from fastapi import APIRouter, Depends, status

from app.modules.users.schemas import UserCreate, UserResponse
from app.modules.users.service import UserService
from app.modules.users.dependencies import get_user_service
from app.modules.users.mapper import to_user_response


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service),
):
    user = user_service.create_user(user_data)
    return to_user_response(user)
