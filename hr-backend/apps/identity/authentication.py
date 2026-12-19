"""
Placeholder for CodexPetra Single Sign-On / Auth Verification (Phase 2).
In Phase 2, this authentication class will verify JWT / session tokens
issued by the primary www.codexpetra.com auth service.
"""
from rest_framework import authentication
from rest_framework import exceptions


class CodexPetraAuthBackend(authentication.BaseAuthentication):
    """Placeholder authentication class for Phase 2."""

    def authenticate(self, request):
        # Phase 1 is completely public (no login required)
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return None  # Unauthenticated, anonymous access allowed

        # Phase 2 stub for token verification
        return None
