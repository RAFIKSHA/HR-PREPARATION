from django.utils.html import strip_tags
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema
from .models import SearchLog, PageViewLog, CandidateProgress, hash_ip
from .serializers import SearchLogSerializer, PageViewLogSerializer, CandidateProgressSerializer
from .throttling import SearchRateThrottle, PageViewRateThrottle
from apps.content.models import Question


class TrackSearchView(APIView):
    """
    Log anonymous search queries with client-observed result counts.
    Rate-limited and sanitized to protect against bot abuse and XSS.
    """
    permission_classes = [AllowAny]
    throttle_classes = [SearchRateThrottle]

    @extend_schema(
        request=SearchLogSerializer,
        responses={201: SearchLogSerializer},
        description="Log an anonymous search query for query volume analysis.",
    )
    def post(self, request):
        serializer = SearchLogSerializer(data=request.data)
        if serializer.is_valid():
            raw_query = serializer.validated_data["query"]
            sanitized_query = strip_tags(raw_query).strip()[:255]

            if not sanitized_query:
                return Response(
                    {"error": "Query cannot be empty."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            x_forwarded = request.META.get("HTTP_X_FORWARDED_FOR")
            ip = x_forwarded.split(",")[0].strip() if x_forwarded else request.META.get("REMOTE_ADDR", "")
            hashed = hash_ip(ip)

            SearchLog.objects.create(
                query=sanitized_query,
                results_count=serializer.validated_data.get("results_count", 0),
                ip_hash=hashed,
            )
            return Response({"status": "logged"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TrackPageView(APIView):
    """
    Log anonymous page views for SEO and content popularity metrics.
    Rate-limited and sanitized against log flooding attacks.
    """
    permission_classes = [AllowAny]
    throttle_classes = [PageViewRateThrottle]

    @extend_schema(
        request=PageViewLogSerializer,
        responses={201: PageViewLogSerializer},
        description="Log an anonymous page view.",
    )
    def post(self, request):
        serializer = PageViewLogSerializer(data=request.data)
        if serializer.is_valid():
            sanitized_path = strip_tags(serializer.validated_data["path"]).strip()[:500]
            sanitized_q_slug = strip_tags(serializer.validated_data.get("question_slug", "")).strip()[:255]
            sanitized_role_slug = strip_tags(serializer.validated_data.get("role_slug", "")).strip()[:120]

            x_forwarded = request.META.get("HTTP_X_FORWARDED_FOR")
            ip = x_forwarded.split(",")[0].strip() if x_forwarded else request.META.get("REMOTE_ADDR", "")
            hashed = hash_ip(ip)

            PageViewLog.objects.create(
                path=sanitized_path,
                question_slug=sanitized_q_slug,
                role_slug=sanitized_role_slug,
                ip_hash=hashed,
            )
            return Response({"status": "logged"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CandidateProgressView(APIView):
    """
    GET /api/analytics/progress/?user_key=... -> List candidate progress records + summary stats.
    POST /api/analytics/progress/ -> Upsert learned, bookmarked, practice_attempts, mock_score, confidence_rating.
    """
    permission_classes = [AllowAny]
    throttle_classes = [PageViewRateThrottle]

    def get(self, request):
        user_key = strip_tags(request.query_params.get("user_key", "")).strip()[:120]
        if not user_key:
            return Response({"items": [], "summary": {"learned": 0, "bookmarked": 0, "practiced": 0}})

        items = CandidateProgress.objects.filter(user_key=user_key).select_related("question").order_by("-updated_at")
        serializer = CandidateProgressSerializer(items, many=True)
        return Response({
            "items": serializer.data,
            "summary": {
                "learned": items.filter(is_learned=True).count(),
                "bookmarked": items.filter(is_bookmarked=True).count(),
                "practiced": items.filter(practice_attempts__gt=0).count(),
            },
        })

    def post(self, request):
        user_key = strip_tags(str(request.data.get("user_key", ""))).strip()[:120]
        question_id = request.data.get("question_id")
        if not user_key or not question_id:
            return Response({"error": "user_key and question_id are required."}, status=status.HTTP_400_BAD_REQUEST)

        question = Question.objects.filter(id=question_id).first()
        if not question:
            return Response({"error": "Question not found."}, status=status.HTTP_404_NOT_FOUND)

        prog, _ = CandidateProgress.objects.get_or_create(user_key=user_key, question=question)
        if "is_learned" in request.data:
            prog.is_learned = bool(request.data["is_learned"])
        if "is_bookmarked" in request.data:
            prog.is_bookmarked = bool(request.data["is_bookmarked"])
        if request.data.get("increment_attempt"):
            prog.practice_attempts += 1
        if "mock_score" in request.data and request.data["mock_score"] is not None:
            prog.mock_score = max(0, min(100, int(request.data["mock_score"])))
        if "confidence_rating" in request.data:
            prog.confidence_rating = max(0, min(5, int(request.data["confidence_rating"])))
        prog.save()

        return Response(CandidateProgressSerializer(prog).data, status=status.HTTP_200_OK)

    def delete(self, request):
        """DPDP Right to Erasure: Permanently delete all CandidateProgress records for user_key."""
        user_key = strip_tags(
            request.query_params.get("user_key") or str(request.data.get("user_key", ""))
        ).strip()[:120]
        if not user_key:
            return Response({"error": "user_key is required."}, status=status.HTTP_400_BAD_REQUEST)

        deleted_count, _ = CandidateProgress.objects.filter(user_key=user_key).delete()
        return Response({"status": "erased", "deleted_records": deleted_count}, status=status.HTTP_200_OK)
