"""Development settings for CodexPetra HR Portal."""
from .base import *  # noqa

DEBUG = True

ALLOWED_HOSTS = ["*"]

# Allow localhost dev servers
CORS_ALLOW_ALL_ORIGINS = True

# Disable manifest static storage in dev to avoid having to run collectstatic locally
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}

# Faster password hasher for local testing
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.MD5PasswordHasher",
]
