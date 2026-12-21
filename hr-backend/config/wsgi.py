"""WSGI config for CodexPetra HR Portal."""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings.prod" if os.getenv("RENDER") else "config.settings.dev",
)

application = get_wsgi_application()
