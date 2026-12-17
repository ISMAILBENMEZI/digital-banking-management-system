from app.modules.users.models import User
from app.modules.users.schemas import UserResponse

def to_user_response(user: User) -> UserResponse:
    return UserResponse.model_validate(user)