"""
Django base settings for CodexPetra HR Portal.
hr.codexpetra.com
"""
import os
import sys
from pathlib import Path
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Add apps folder to sys.path so apps can be imported cleanly
sys.path.insert(0, str(BASE_DIR))

SECRET_KEY = os.getenv("SECRET_KEY", "insecure-dev-key-codexpetra-hr")

DEBUG = False

_raw_hosts = os.getenv("ALLOWED_HOSTS") or os.getenv("DJANGO_ALLOWED_HOSTS") or ""
_default_hosts = [
    "localhost",
    "127.0.0.1",
    "testserver",
    ".onrender.com",
    "hr.codexpetra.com",
    "api-hr.codexpetra.com",
]
ALLOWED_HOSTS = list(
    dict.fromkeys(
        [host.strip() for host in _raw_hosts.split(",") if host.strip()] + _default_hosts
    )
)

# Application definition
DJANGO_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "whitenoise.runserver_nostatic",
    "django.contrib.staticfiles",
]

THIRD_PARTY_APPS = [
    "rest_framework",
    "corsheaders",
    "django_filters",
    "drf_spectacular",
]

LOCAL_APPS = [
    "apps.taxonomy.apps.TaxonomyConfig",
    "apps.content.apps.ContentConfig",
    "apps.identity.apps.IdentityConfig",
    "apps.analytics.apps.AnalyticsConfig",
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

# Database: Supabase PostgreSQL (via standard psycopg) or fallback to local SQLite
DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL:
    _is_postgres = DATABASE_URL.startswith(("postgres://", "postgresql://"))
    DATABASES = {
        "default": dj_database_url.config(
            default=DATABASE_URL,
            conn_max_age=600,
            conn_health_checks=True,
            ssl_require=_is_postgres and not os.getenv("DEBUG", "False").lower() == "true",
        )
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Internationalization
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# CORS Configuration
CORS_ALLOW_ALL_ORIGINS = False
_raw_cors = os.getenv("CORS_ALLOWED_ORIGINS", "")
CORS_ALLOWED_ORIGINS = list(
    dict.fromkeys(
        [origin.strip() for origin in _raw_cors.split(",") if origin.strip()]
        + [
            "http://localhost:5173",
            "http://127.0.0.1:5173",
            "http://localhost:4173",
            "http://127.0.0.1:4173",
            "https://hr.codexpetra.com",
            "https://www.hr.codexpetra.com",
        ]
    )
)
CORS_ALLOWED_ORIGIN_REGEXES = [
    r"^https://.*\.vercel\.app$",
]
CORS_ALLOW_CREDENTIALS = False

# Django REST Framework
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 20,
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon": os.getenv("SEARCH_RATE_LIMIT", "30/min"),
    },
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],
}

# Security Hardening & Safe Defaults
DATA_UPLOAD_MAX_MEMORY_SIZE = 2621440  # 2.5MB maximum payload size to prevent DoS
DATA_UPLOAD_MAX_NUMBER_FIELDS = 100    # Prevents CPU exhaustion via hash collision
SECURE_CONTENT_TYPE_NOSNIFF = True     # Prevents MIME confusion attacks
X_FRAME_OPTIONS = "DENY"               # Prevents Clickjacking
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"

# OpenAPI Docs (drf-spectacular)
SPECTACULAR_SETTINGS = {
    "TITLE": "CodexPetra HR Interview Preparation Portal API",
    "DESCRIPTION": (
        "Public REST API powering hr.codexpetra.com. Features multi-profile answer versions "
        "(Fresher, Experienced, Technical, Simple English, Professional, Internship), "
        "taxonomies, companies, and anonymous search tracking."
    ),
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "COMPONENT_SPLIT_REQUEST": True,
}
