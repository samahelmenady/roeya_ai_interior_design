"""Typed exceptions for external AI providers."""

from __future__ import annotations


class CloudflareError(Exception):
    """Base class for Cloudflare Workers AI errors with a machine-readable tag."""

    def __init__(self, message: str, error_type: str):
        super().__init__(message)
        self.error_type = error_type


class CfAuthError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_AUTH_ERROR")


class CfQuotaError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_QUOTA_ERROR")


class CfInvalidRequestError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_INVALID_REQUEST")


class CfInvalidResponseError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_INVALID_RESPONSE")


class CfTransientError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_TRANSIENT")


class CfUnsupportedImageError(CloudflareError):
    """Raised when an image format is not supported by Cloudflare (e.g. HEIC/HEIF)."""

    def __init__(self, message: str):
        super().__init__(message, "CF_UNSUPPORTED_IMAGE")
