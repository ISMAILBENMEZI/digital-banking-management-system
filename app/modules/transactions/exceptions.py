from app.core.exceptions import DBMSException


class BlockedAccountException(DBMSException):
    def __init__(self):
        super().__init__(
            message="This account is blocked.",
            status_code=400,
        )


class BlockedUserException(DBMSException):
    def __init__(self):
        super().__init__(
            message="A blocked user cannot perform transactions.",
            status_code=400,
        )


class InsufficientBalanceException(DBMSException):
    def __init__(self):
        super().__init__(
            message="Insufficient account balance.",
            status_code=400,
        )


class WithdrawalLimitExceededException(DBMSException):
    def __init__(self, message: str):
        super().__init__(message=message, status_code=400)


class InvalidTransferException(DBMSException):
    def __init__(self, message: str):
        super().__init__(message=message, status_code=400)


class InvalidDateRangeException(DBMSException):
    def __init__(self):
        super().__init__(
            message="Start date cannot be greater than end date.",
            status_code=400,
        )


class InvalidAmountRangeException(DBMSException):
    def __init__(self):
        super().__init__(
            message="Minimum amount cannot be greater than maximum amount.",
            status_code=400,
        )
