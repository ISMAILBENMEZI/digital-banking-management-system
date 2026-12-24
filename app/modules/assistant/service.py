from abc import ABC, abstractmethod
from app.modules.assistant.schemas import AssistantRequest


class AssistantService(ABC):
    @abstractmethod
    def generate_response(
        self,
        request: AssistantRequest,
    ) -> str:
        pass
