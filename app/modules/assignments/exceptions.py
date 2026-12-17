from app.core.exceptions import DBMSException


class InvalidClientException(DBMSException):
    def __init__(self):
        super().__init__(
            message="The specified user is not a client.",
            status_code=400,
        )


class InvalidManagerException(DBMSException):
    def __init__(self):
        super().__init__(
            message="The specified user is not a manager.",
            status_code=400,
        )


class ManagerBlockedException(DBMSException):
    def __init__(self):
        super().__init__(
            message="A blocked manager cannot be assigned to a client.",
            status_code=400,
        )


class ClientAlreadyAssignedException(DBMSException):
    def __init__(self):
        super().__init__(
            message="This client already has a manager.",
            status_code=409,
        )
