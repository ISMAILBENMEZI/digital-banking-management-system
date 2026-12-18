from app.core.exceptions import DBMSException


class InvalidAccountOwnerException(DBMSException):
    def __init__(self):
        super().__init__(
            message="Only clients can own bank accounts.",
            status_code=400,
        )


class BlockedClientException(DBMSException):
    def __init__(self):
        super().__init__(
            message="A blocked client cannot have a new account.",
            status_code=400,
        )


class AccountAlreadyExistsException(DBMSException):
    def __init__(self):
        super().__init__(
            message="The client already has an account of this type.",
            status_code=409,
        )


class AccountNotFoundException(DBMSException):
    def __init__(self):
        super().__init__(
            message="Account not found.",
            status_code=404,
        )
