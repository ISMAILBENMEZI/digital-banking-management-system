import logging

from google import genai
from google.genai import types

from app.core.config import settings

from app.modules.assistant.service import AssistantService
from app.modules.assistant.schemas import AssistantRequest
from app.modules.assistant.prompts import SYSTEM_PROMPT

from app.modules.assistant.exceptions import (
    AssistantProviderException,
    AssistantConfigurationException,
)


logger = logging.getLogger(__name__)

class AssistantServiceImpl(AssistantService):
    def generate_response(self, request:AssistantRequest) -> str:
        if not settings.GEMINI_API_KEY:
            raise AssistantConfigurationException()

        try:
            client = genai.Client(
                api_key=settings.GEMINI_API_KEY
            )

            response = client.models.generate_content(
                model=settings.GEMINI_MODEL,
                contents=request.message,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=settings.GEMINI_TEMPERATURE,
                    top_p=settings.GEMINI_TOP_P,
                    max_output_tokens=settings.GEMINI_MAX_TOKENS,
                ),
            )

            if not response.text:
                raise AssistantProviderException()

            return response.text.strip()

        except AssistantProviderException:
            raise 

        except Exception:
            logger.exception(
                "Failed to generate banking assistant response"
            )
            raise AssistantProviderException()