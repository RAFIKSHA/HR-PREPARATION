"""Production settings for CodexPetra HR Portal."""
import os
from django.core.exceptions import ImproperlyConfigured
from .base import *  # noqa

DEBUG = False

# Enforce secure SECRET_KEY in production: Cannot be blank, default, or insecure
secret_key = os.getenv("SECRET_KEY")
if not secret_key or "insecure" in secret_key.lower():
    raise ImproperlyConfigured(
        "CRITICAL SECURITY: In production, the SECRET_KEY environment variable must be set to a secure, random secret key!"
    )
SECRET_KEY = secret_key

# Security hardening
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = os.getenv("SECURE_SSL_REDIRECT", "True").lower() == "true"
SECURE_REDIRECT_EXEMPT = [r"^$", r"^health/?$", r"^api/health/?$"]
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
