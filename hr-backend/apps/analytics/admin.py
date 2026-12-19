from django.contrib import admin
from .models import SearchLog, PageViewLog


@admin.register(SearchLog)
class SearchLogAdmin(admin.ModelAdmin):
    list_display = ("query", "results_count", "created_at")
    list_filter = ("created_at",)
    search_fields = ("query",)
    readonly_fields = ("query", "results_count", "ip_hash", "created_at")


@admin.register(PageViewLog)
class PageViewLogAdmin(admin.ModelAdmin):
    list_display = ("path", "question_slug", "role_slug", "created_at")
    list_filter = ("created_at", "role_slug")
    search_fields = ("path", "question_slug", "role_slug")
    readonly_fields = ("path", "question_slug", "role_slug", "ip_hash", "created_at")
