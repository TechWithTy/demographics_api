class DemographicsAPIError(Exception):
    """Base exception for Demographics API errors."""


class DemographicsAPIRequestError(DemographicsAPIError):
    """Raised for request/HTTP related errors."""


class DemographicsAPIConfigError(DemographicsAPIError):
    """Raised for configuration issues (e.g., missing base URL)."""