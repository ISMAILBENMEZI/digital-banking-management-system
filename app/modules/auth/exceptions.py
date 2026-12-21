from app.core.exceptions import DBMSException


class InvalidCredentialsException(DBMSException):
    def __init__(self):
        super().__init__("Invalid email or password.", 401)


class InvalidTokenException(DBMSException):
    def __init__(self):
        super().__init__("Invalid or expired token.", 401)


class InvalidTokenTypeException(DBMSException):
    def __init__(self):
        super().__init__("Invalid token type.", 401)


class BlockedUserException(DBMSException):
    def __init__(self):
        super().__init__("Blocked users cannot access the application.", 403)
