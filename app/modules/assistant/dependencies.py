from app.modules.assistant.service import AssistantService
from app.modules.assistant.service_impl import AssistantServiceImpl


def get_assistant_service() -> AssistantService:
    return AssistantServiceImpl()


