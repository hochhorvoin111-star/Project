"""Our own errors. All of them inherit from SIMSError, so one 'except SIMSError' catches all."""


class SIMSError(Exception):
    pass


class ValidationError(SIMSError):
    """Wrong input (bad name, bad score, bad date ...)."""


class NotFoundError(SIMSError):
    """Student, course, teacher or department does not exist."""


class DuplicateError(SIMSError):
    """ID already exists."""


class EnrollmentError(SIMSError):
    """Course is full, or student is already in / not in the course."""


class FileError(SIMSError):
    """Cannot read or write the data file."""
