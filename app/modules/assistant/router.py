from fastapi import APIRouter, Depends

from app.modules.assistant.schemas import (
    AssistantRequest,
    AssistantResponse,
)

from app.modules.assistant.service import AssistantService
from app.modules.assistant.dependencies import get_assistant_service

from app.modules.auth.dependencies import get_current_user


router = APIRouter(
    prefix = "/assistant",
    tags=["Banking Assistant"],
    dependencies=[Depends(get_current_user)],
)

@router.post(
    "/chat",
    response_model = AssistantResponse,
)
def chat(
    request:AssistantRequest,
    assistant_service:AssistantService = Depends(
        get_assistant_service
    ),
):
    answer = assistant_service.generate_response(request)

    return AssistantResponse(answer=answer)

