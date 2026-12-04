class InvalidInputError(Exception):
    """Raised when user input is invalid or out of expected range."""
    pass


class UserNotFoundError(Exception):
    """Raised when a user, patient, or doctor cannot be found in the system."""
    pass


class DuplicateDataError(Exception):
    """Raised when attempting to register duplicate records."""
    pass