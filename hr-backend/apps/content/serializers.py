from rest_framework import serializers
from drf_spectacular.utils import extend_schema_field
from .models import (
    Category,
    Company,
    Question,
    QuestionMapping,
    AnswerVersion,
    Resource,
    ContentStatus,
)
from apps.taxonomy.serializers import RoleSerializer, CompanyTypeSerializer


class CategorySerializer(serializers.ModelSerializer):
    question_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Category
        fields = ["id", "name", "slug", "description", "order", "question_count"]


class ResourceSerializer(serializers.ModelSerializer):
    source_type_label = serializers.CharField(source="get_source_type_display", read_only=True)
    reliability_label = serializers.CharField(source="get_reliability_classification_display", read_only=True)

    class Meta:
        model = Resource
        fields = [
            "id",
            "source_name",
            "source_url",
            "source_type",
            "source_type_label",
            "reliability_classification",
            "reliability_label",
            "access_date",
        ]


class CompanySerializer(serializers.ModelSerializer):
    company_type_name = serializers.CharField(
        source="company_type.name", read_only=True, default=""
    )
    company_type_slug = serializers.CharField(
        source="company_type.slug", read_only=True, default=""
    )
    question_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Company
        fields = [
            "id",
            "name",
            "slug",
            "company_type",
            "company_type_name",
            "company_type_slug",
            "industry",
            "logo_url",
            "website",
            "careers_url",
            "description",
            "business_model",
            "products_services",
            "major_technologies",
            "company_values",
            "work_culture",
            "interview_stages",
            "aptitude_pattern",
            "questions_to_ask",
            "prep_resources",
            "last_verified",
            "question_count",
        ]


class AnswerVersionPublicSerializer(serializers.ModelSerializer):
    profile_label = serializers.CharField(source="get_profile_display", read_only=True)

    class Meta:
        model = AnswerVersion
        fields = [
            "id",
            "profile",
            "profile_label",
            "sample_response",
            "situation",
            "task",
            "action",
            "result",
            "key_points",
            "keywords",
            "why_it_works",
            "common_mistakes",
            "personalization_tips",
            "speaking_guidance",
            "faster_approach",
            "follow_up_questions",
            "updated_at",
        ]


class RelatedQuestionSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    company_name = serializers.CharField(source="company.name", read_only=True, default=None)

    class Meta:
        model = Question
        fields = [
            "id",
            "text",
            "slug",
            "category_name",
            "company_name",
            "interview_round",
            "difficulty",
            "is_star_method",
            "candidate_reported_label",
        ]


class QuestionListSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    role_name = serializers.CharField(source="role.name", read_only=True, default=None)
    role_slug = serializers.CharField(source="role.slug", read_only=True, default=None)
    company_name = serializers.CharField(source="company.name", read_only=True, default=None)
    company_slug = serializers.CharField(source="company.slug", read_only=True, default=None)
    is_common = serializers.BooleanField(read_only=True)
    candidate_reported_label = serializers.CharField(read_only=True)
    available_profiles = serializers.SerializerMethodField()
    mapped_companies_count = serializers.SerializerMethodField()
    mapped_companies = serializers.SerializerMethodField()

    class Meta:
        model = Question
        fields = [
            "id",
            "text",
            "slug",
            "category",
            "subcategory",
            "interview_round",
            "difficulty",
            "question_type",
            "experience_level",
            "role_name",
            "role_slug",
            "company_name",
            "company_slug",
            "is_common",
            "candidate_reported_label",
            "mapped_companies_count",
            "mapped_companies",
            "is_star_method",
            "is_featured",
            "available_profiles",
            "last_verified",
            "created_at",
            "updated_at",
        ]

    @extend_schema_field(serializers.ListField(child=serializers.CharField()))
    def get_available_profiles(self, obj):
        if hasattr(obj, "_prefetched_objects_cache") and "answer_versions" in obj._prefetched_objects_cache:
            return [v.profile for v in obj.answer_versions.all() if v.status == ContentStatus.PUBLISHED]
        return list(
            obj.answer_versions.filter(status=ContentStatus.PUBLISHED).values_list(
                "profile", flat=True
            )
        )

    @extend_schema_field(serializers.IntegerField())
    def get_mapped_companies_count(self, obj):
        if hasattr(obj, "_prefetched_objects_cache") and "mappings" in obj._prefetched_objects_cache:
            return len({m.company_id for m in obj.mappings.all() if m.company_id})
        return obj.mappings.filter(company__isnull=False).values("company_id").distinct().count()

    @extend_schema_field(serializers.ListField(child=serializers.DictField()))
    def get_mapped_companies(self, obj):
        if hasattr(obj, "_prefetched_objects_cache") and "mappings" in obj._prefetched_objects_cache:
            seen = {}
            for m in obj.mappings.all():
                if m.company and m.company.slug not in seen:
                    seen[m.company.slug] = {"name": m.company.name, "slug": m.company.slug}
            return list(seen.values())[:6]
        qs = obj.mappings.filter(company__isnull=False).select_related("company")
        seen = {}
        for m in qs:
            if m.company.slug not in seen:
                seen[m.company.slug] = {"name": m.company.name, "slug": m.company.slug}
        return list(seen.values())[:6]


class QuestionDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    role_name = serializers.CharField(source="role.name", read_only=True, default=None)
    role_slug = serializers.CharField(source="role.slug", read_only=True, default=None)
    company = CompanySerializer(read_only=True)
    is_common = serializers.BooleanField(read_only=True)
    candidate_reported_label = serializers.CharField(read_only=True)
    answer_versions = serializers.SerializerMethodField()
    related_questions = serializers.SerializerMethodField()
    mapped_companies = serializers.SerializerMethodField()
    mapped_roles = serializers.SerializerMethodField()
    sources = serializers.SerializerMethodField()

    class Meta:
        model = Question
        fields = [
            "id",
            "text",
            "slug",
            "category",
            "subcategory",
            "interview_round",
            "difficulty",
            "question_type",
            "experience_level",
            "role_name",
            "role_slug",
            "company",
            "is_common",
            "candidate_reported_label",
            "mapped_companies",
            "mapped_roles",
            "sources",
            "is_star_method",
            "is_featured",
            "answer_versions",
            "related_questions",
            "last_verified",
            "created_at",
            "updated_at",
        ]

    @extend_schema_field(AnswerVersionPublicSerializer(many=True))
    def get_answer_versions(self, obj):
        if hasattr(obj, "_prefetched_objects_cache") and "answer_versions" in obj._prefetched_objects_cache:
            published_versions = [v for v in obj.answer_versions.all() if v.status == ContentStatus.PUBLISHED]
        else:
            published_versions = obj.answer_versions.filter(status=ContentStatus.PUBLISHED)
        return AnswerVersionPublicSerializer(published_versions, many=True).data

    @extend_schema_field(RelatedQuestionSerializer(many=True))
    def get_related_questions(self, obj):
        related = (
            Question.objects.filter(status=ContentStatus.PUBLISHED)
            .exclude(id=obj.id)
            .filter(category=obj.category)
            .select_related("category", "company")
            .order_by("-is_featured", "-created_at")[:4]
        )
        return RelatedQuestionSerializer(related, many=True).data

    @extend_schema_field(serializers.ListField(child=serializers.DictField()))
    def get_mapped_companies(self, obj):
        qs = obj.mappings.filter(company__isnull=False).select_related("company")
        seen = {}
        for m in qs:
            if m.company.slug not in seen:
                seen[m.company.slug] = {"name": m.company.name, "slug": m.company.slug}
        return list(seen.values())

    @extend_schema_field(serializers.ListField(child=serializers.DictField()))
    def get_mapped_roles(self, obj):
        qs = obj.mappings.filter(role__isnull=False).select_related("role")
        seen = {}
        for m in qs:
            if m.role.slug not in seen:
                seen[m.role.slug] = {"name": m.role.name, "slug": m.role.slug}
        return list(seen.values())

    @extend_schema_field(ResourceSerializer(many=True))
    def get_sources(self, obj):
        qs = obj.mappings.filter(source__isnull=False).select_related("source")
        seen = {}
        for m in qs:
            if m.source_id not in seen:
                seen[m.source_id] = m.source
        return ResourceSerializer(list(seen.values()), many=True).data


class SitemapQuestionItemSerializer(serializers.Serializer):
    slug = serializers.CharField()
    updated_at = serializers.DateTimeField()


class SitemapResponseSerializer(serializers.Serializer):
    questions = SitemapQuestionItemSerializer(many=True)
    categories = serializers.ListField(child=serializers.CharField())
    roles = serializers.ListField(child=serializers.CharField())
    companies = serializers.ListField(child=serializers.CharField())
