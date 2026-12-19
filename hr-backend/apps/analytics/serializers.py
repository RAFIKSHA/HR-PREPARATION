from rest_framework import serializers
from .models import SearchLog, PageViewLog, CandidateProgress


class SearchLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = SearchLog
        fields = ["id", "query", "results_count", "created_at"]
        read_only_fields = ["id", "created_at"]


class PageViewLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = PageViewLog
        fields = ["id", "path", "question_slug", "role_slug", "created_at"]
        read_only_fields = ["id", "created_at"]


class CandidateProgressSerializer(serializers.ModelSerializer):
    question_slug = serializers.CharField(source="question.slug", read_only=True)
    question_text = serializers.CharField(source="question.text", read_only=True)
    interview_round = serializers.CharField(source="question.interview_round", read_only=True)

    class Meta:
        model = CandidateProgress
        fields = [
            "id",
            "user_key",
            "question",
            "question_slug",
            "question_text",
            "interview_round",
            "is_learned",
            "is_bookmarked",
            "practice_attempts",
            "mock_score",
            "confidence_rating",
            "updated_at",
        ]
        read_only_fields = ["id", "updated_at"]
