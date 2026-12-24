from app.core.exceptions import DBMSException


class AssistantProviderException(DBMSException):
    def __init__(self):
        super().__init__(
            message="The banking assistant is temporarily unavailable.",
            status_code=503,
        )


class AssistantConfigurationException(DBMSException):
    def __init__(self):
        super().__init__(
            message="The banking assistant is not configured.",
            status_code=503,
        )
