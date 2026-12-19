"""Identity views placeholder for Phase 2."""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny


class IdentityStatusView(APIView):
    """Health check for identity service integration (Phase 2 placeholder)."""
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            "status": "ready",
            "phase": 2,
            "message": "CodexPetra authentication module ready for activation."
        })
