from django.db.models import Case, Count, IntegerField, Q, Value, When
from django_filters import rest_framework as filters
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema

from .models import Category, Company, Question, ContentStatus
from .serializers import (
    CategorySerializer,
    CompanySerializer,
    QuestionListSerializer,
    QuestionDetailSerializer,
    SitemapResponseSerializer,
)
from apps.taxonomy.models import Role


class QuestionFilter(filters.FilterSet):
    category = filters.CharFilter(field_name="category__slug", lookup_expr="iexact")
    role = filters.CharFilter(method="filter_role")
    company = filters.CharFilter(method="filter_company")
    industry = filters.CharFilter(method="filter_industry")
    interview_round = filters.CharFilter(field_name="interview_round", lookup_expr="iexact")
    difficulty = filters.CharFilter(field_name="difficulty", lookup_expr="iexact")
    experience_level = filters.CharFilter(method="filter_experience_level")
    question_type = filters.CharFilter(field_name="question_type", lookup_expr="iexact")
    featured = filters.BooleanFilter(field_name="is_featured")
    is_star_method = filters.BooleanFilter(field_name="is_star_method")
    is_common = filters.BooleanFilter(method="filter_is_common")

    class Meta:
        model = Question
        fields = [
            "category",
            "role",
            "company",
            "industry",
            "interview_round",
            "difficulty",
            "experience_level",
            "question_type",
            "featured",
            "is_star_method",
            "is_common",
        ]

    def filter_company(self, queryset, name, value):
        return queryset.filter(
            Q(company__slug__iexact=value) | Q(mappings__company__slug__iexact=value)
        )

    def filter_role(self, queryset, name, value):
        return queryset.filter(
            Q(role__slug__iexact=value) | Q(mappings__role__slug__iexact=value)
        )

    def filter_industry(self, queryset, name, value):
        return queryset.filter(
            Q(company__company_type__slug__iexact=value)
            | Q(mappings__company__company_type__slug__iexact=value)
        )

    def filter_experience_level(self, queryset, name, value):
        if value.lower() in ["fresher", "experienced"]:
            return queryset.filter(Q(experience_level__iexact=value) | Q(experience_level="both"))
        return queryset

    def filter_is_common(self, queryset, name, value):
        if value is True:
            return queryset.filter(company__isnull=True)
        elif value is False:
            return queryset.filter(company__isnull=False)
        return queryset


class QuestionListView(generics.ListAPIView):
    """
    Public listing of published Master Questions.
    Supports M2M QuestionMapping filtering by company, role, industry, round, difficulty, and search.
    """
    serializer_class = QuestionListSerializer
    permission_classes = [AllowAny]
    filterset_class = QuestionFilter
    search_fields = [
        "text",
        "subcategory",
        "category__name",
        "role__name",
        "company__name",
        "mappings__company__name",
        "answer_versions__sample_response",
    ]

    def get_queryset(self):
        qs = (
            Question.objects.filter(status=ContentStatus.PUBLISHED)
            .select_related("category", "role", "company")
            .prefetch_related("answer_versions", "mappings__company")
        )

        role_slug = self.request.query_params.get("role", "").strip()
        company_slug = self.request.query_params.get("company", "").strip()

        if role_slug:
            # Put domain Technical/System Design/Aptitude questions FIRST for the tapped role!
            qs = qs.annotate(
                sort_priority=Case(
                    When(interview_round__in=["technical", "system_design"], then=Value(0)),
                    When(interview_round="aptitude", then=Value(1)),
                    When(interview_round="puzzle", then=Value(2)),
                    When(interview_round="behavioral", then=Value(3)),
                    default=Value(4),
                    output_field=IntegerField(),
                )
            ).order_by("sort_priority", "-is_featured", "subcategory", "id")
        elif company_slug:
            # Put company-specific questions FIRST, then Technical/Domain, then Common HR/Behavioral!
            qs = qs.annotate(
                sort_priority=Case(
                    When(company__slug__iexact=company_slug, then=Value(0)),
                    When(interview_round__in=["technical", "system_design"], then=Value(1)),
                    When(interview_round="aptitude", then=Value(2)),
                    When(interview_round="puzzle", then=Value(3)),
                    default=Value(4),
                    output_field=IntegerField(),
                )
            ).order_by("sort_priority", "category__order", "-is_featured", "id")
        else:
            qs = qs.order_by("company__name", "category__order", "-is_featured", "id")

        return qs.distinct()


class QuestionDetailView(generics.RetrieveAPIView):
    """Public detail of a published Master Question by slug."""
    serializer_class = QuestionDetailSerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"
    lookup_value_regex = r"[a-zA-Z0-9_-]+"

    def get_queryset(self):
        return (
            Question.objects.filter(status=ContentStatus.PUBLISHED)
            .select_related("category", "role", "company")
            .prefetch_related("answer_versions", "mappings__company", "mappings__role", "mappings__source")
        )


class MockInterviewView(APIView):
    """
    Generates a randomized set of published questions for Mock Interviews,
    Timed Aptitude Practice, or Puzzle Challenges.
    """
    permission_classes = [AllowAny]

    def get(self, request):
        round_type = request.query_params.get("round", "").strip()
        company_slug = request.query_params.get("company", "").strip()
        role_slug = request.query_params.get("role", "").strip()
        difficulty = request.query_params.get("difficulty", "").strip()
        try:
            limit = min(20, max(1, int(request.query_params.get("limit", 5))))
        except ValueError:
            limit = 5

        qs = Question.objects.filter(status=ContentStatus.PUBLISHED)
        if round_type:
            qs = qs.filter(interview_round__iexact=round_type)
        if company_slug:
            qs = qs.filter(
                Q(company__slug__iexact=company_slug) | Q(mappings__company__slug__iexact=company_slug)
            )
        if role_slug:
            qs = qs.filter(
                Q(role__slug__iexact=role_slug) | Q(mappings__role__slug__iexact=role_slug)
            )
        if difficulty:
            qs = qs.filter(difficulty__iexact=difficulty)

        qs = (
            qs.select_related("category", "role", "company")
            .prefetch_related("answer_versions", "mappings__company")
            .distinct()
            .order_by("?")[:limit]
        )

        serializer = QuestionDetailSerializer(qs, many=True)
        return Response({"count": len(serializer.data), "questions": serializer.data})


class CategoryListView(generics.ListAPIView):
    """List of all question categories with published question counts."""
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    pagination_class = None

    def get_queryset(self):
        return (
            Category.objects.annotate(
                question_count=Count(
                    "questions",
                    filter=Q(questions__status=ContentStatus.PUBLISHED),
                    distinct=True,
                )
            )
            .order_by("order", "name")
        )


class CompanyListView(generics.ListAPIView):
    """List of companies with published question counts (direct + M2M mapped)."""
    serializer_class = CompanySerializer
    permission_classes = [AllowAny]
    pagination_class = None

    def get_queryset(self):
        industry = self.request.query_params.get("industry", "").strip()
        qs = Company.objects.select_related("company_type").annotate(
            question_count=Count(
                "question_mappings__question",
                filter=Q(question_mappings__question__status=ContentStatus.PUBLISHED),
                distinct=True,
            )
        )
        if industry:
            qs = qs.filter(company_type__slug__iexact=industry)
        return qs.order_by("name")


class CompanyDetailView(generics.RetrieveAPIView):
    """Full Company Profile endpoint (overview, culture, interview stages, technologies, resources)."""
    serializer_class = CompanySerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return Company.objects.select_related("company_type").annotate(
            question_count=Count(
                "question_mappings__question",
                filter=Q(question_mappings__question__status=ContentStatus.PUBLISHED),
                distinct=True,
            )
        )


class SitemapDataView(APIView):
    """Provides all published slugs for static pre-rendering, sitemap.xml, and SEO."""
    permission_classes = [AllowAny]

    @extend_schema(
        responses={200: SitemapResponseSerializer},
        description="Returns list of all published slugs for SSG pre-rendering and sitemap generation."
    )
    def get(self, request):
        questions = list(
            Question.objects.filter(status=ContentStatus.PUBLISHED).values(
                "slug", "updated_at"
            )
        )
        categories = list(
            Category.objects.filter(
                questions__status=ContentStatus.PUBLISHED
            ).distinct().values_list("slug", flat=True)
        )
        roles = list(
            Role.objects.filter(is_active=True).values_list("slug", flat=True)
        )
        companies = list(Company.objects.values_list("slug", flat=True))

        return Response({
            "questions": questions,
            "categories": categories,
            "roles": roles,
            "companies": companies,
        })
