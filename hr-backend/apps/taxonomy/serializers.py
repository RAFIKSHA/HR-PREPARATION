from rest_framework import serializers
from .models import Role, CompanyType


class RoleSerializer(serializers.ModelSerializer):
    question_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Role
        fields = ["id", "name", "slug", "description", "order", "question_count"]


class CompanyTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyType
        fields = ["id", "name", "slug", "description"]
