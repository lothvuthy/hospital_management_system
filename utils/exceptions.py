class InvalidInputError(Exception):
    """Raised when input is invalid or out of expected range."""
    pass

class UserNotFoundError(Exception):
    """Raised when a user or patient cannot be found in the system."""
    pass