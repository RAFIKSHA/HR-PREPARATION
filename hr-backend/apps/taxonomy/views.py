from django.db.models import Count, Q
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import Role
from .serializers import RoleSerializer


class RoleListView(generics.ListAPIView):
    """
    Returns the list of the 7 core roles, with counts of published questions.
    """
    serializer_class = RoleSerializer
    permission_classes = [AllowAny]
    pagination_class = None

    def get_queryset(self):
        return (
            Role.objects.filter(is_active=True)
            .annotate(
                question_count=Count(
                    "questions",
                    filter=Q(questions__status="published"),
                    distinct=True,
                )
            )
            .order_by("order", "name")
        )
