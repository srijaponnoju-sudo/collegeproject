"""Error conventions: raise a subclass of ACDError with a message saying what to fix."""


class ACDError(Exception):
    """Base class for all project errors."""


class ConfigError(ACDError):
    """A configuration file is missing or invalid."""


class DataValidationError(ACDError):
    """Input data does not meet requirements."""
