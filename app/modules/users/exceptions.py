from app.core.exceptions import DBMSException


class UserAlreadyExistsException(DBMSException):
    def __init__(self):
        super().__init__(
            message="A user with this email already exists.",
            status_code=409,
        )


class RoleNotFoundException(DBMSException):
    def __init__(self):
        super().__init__(
            message="The requested role was not found.",
            status_code=404,
        )


class UserNotFoundException(DBMSException):
    def __init__(self):
        super().__init__(
            message="User not found.",
            status_code=404,
        )


class UserEmailAlreadyExistsException(DBMSException):
    def __init__(self):
        super().__init__(
            "Email already exists.",
            409,
        )
