from typing import Optional, Dict, Any


class AppException(Exception):
    """Base application exception."""
    def __init__(
        self,
        message: str,
        code: str = "INTERNAL_ERROR",
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message)
        self.message = message
        self.code = code
        self.status_code = status_code
        self.details = details or {}


class InvalidInputError(AppException):
    """Raised when user input violates validation constraints."""
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            code="INVALID_INPUT",
            status_code=400,
            details=details,
        )


class PayloadTooLargeError(AppException):
    """Raised when text or file size exceeds allowed limits."""
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            code="PAYLOAD_TOO_LARGE",
            status_code=413,
            details=details,
        )


class FileProcessingError(AppException):
    """Raised when an uploaded file cannot be parsed or decoded."""
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            code="FILE_PROCESSING_ERROR",
            status_code=400,
            details=details,
        )


class AIProviderError(AppException):
    """Raised when the AI inference provider returns an error or service failure."""
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            code="AI_PROVIDER_ERROR",
            status_code=502,
            details=details,
        )


class AIServiceTimeoutError(AppException):
    """Raised when the AI provider times out."""
    def __init__(self, message: str = "AI service request timed out. Please try again.", details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            code="AI_SERVICE_TIMEOUT",
            status_code=504,
            details=details,
        )
