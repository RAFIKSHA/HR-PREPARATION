from django.contrib import admin, messages
from django.utils.html import format_html
from .models import Category, Company, Question, AnswerVersion, ContentStatus


class AnswerVersionInline(admin.StackedInline):
    model = AnswerVersion
    extra = 0
    fields = (
        ("profile", "status"),
        "sample_response",
        ("situation", "task"),
        ("action", "result"),
        "key_points",
        "why_it_works",
        "common_mistakes",
        "personalization_tips",
    )
    classes = ("collapse",)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "order", "question_count")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}

    def question_count(self, obj):
        return obj.questions.count()
    question_count.short_description = "Questions"


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "company_type", "question_count")
    list_filter = ("company_type",)
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}

    def question_count(self, obj):
        return obj.questions.count()
    question_count.short_description = "Reported Questions"


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = (
        "text_preview",
        "category",
        "role",
        "company_or_common",
        "is_star_method",
        "is_featured",
        "status_badge",
        "version_count",
    )
    list_filter = (
        "status",
        "category",
        "role",
        "company",
        "is_star_method",
        "is_featured",
    )
    search_fields = ("text", "slug")
    prepopulated_fields = {"slug": ("text",)}
    inlines = [AnswerVersionInline]
    actions = [
        "action_submit_for_review",
        "action_publish_with_versions",
        "action_unpublish_to_draft",
    ]

    def text_preview(self, obj):
        return obj.text[:65] + "..." if len(obj.text) > 65 else obj.text
    text_preview.short_description = "Question Text"

    def company_or_common(self, obj):
        if obj.company:
            return format_html(
                '<span style="color:#b45309;font-weight:600;">{}</span> '
                '<span style="color:#64748b;font-size:0.8em;">(Reported)</span>',
                obj.company.name,
            )
        return format_html('<span style="color:#15803d;font-weight:600;">Common</span>')
    company_or_common.short_description = "Type / Company"

    def status_badge(self, obj):
        colors = {
            ContentStatus.DRAFT: "#64748b",
            ContentStatus.REVIEW: "#d97706",
            ContentStatus.PUBLISHED: "#16a34a",
        }
        color = colors.get(obj.status, "#64748b")
        return format_html(
            '<span style="background-color:{};color:white;padding:3px 8px;border-radius:12px;font-size:0.85em;font-weight:600;">{}</span>',
            color,
            obj.get_status_display(),
        )
    status_badge.short_description = "Status"

    def version_count(self, obj):
        count = obj.answer_versions.count()
        published_count = obj.answer_versions.filter(status=ContentStatus.PUBLISHED).count()
        return format_html(
            "<b>{}</b> / 6 <span style='color:#64748b;'>({} published)</span>",
            count,
            published_count,
        )
    version_count.short_description = "Profiles"

    @admin.action(description="Workflow: Submit selected questions for Quality Check")
    def action_submit_for_review(self, request, queryset):
        updated = queryset.update(status=ContentStatus.REVIEW)
        self.message_user(
            request,
            f"{updated} question(s) moved to Quality Check.",
            level=messages.INFO,
        )

    @admin.action(description="Workflow: Publish selected questions (and their versions)")
    def action_publish_with_versions(self, request, queryset):
        count = 0
        for q in queryset:
            q.status = ContentStatus.PUBLISHED
            q.save()
            # Also publish any versions that are in review or draft
            q.answer_versions.update(status=ContentStatus.PUBLISHED)
            count += 1
        self.message_user(
            request,
            f"{count} question(s) and their answer versions successfully published.",
            level=messages.SUCCESS,
        )

    @admin.action(description="Workflow: Move selected questions to Draft (Unpublish)")
    def action_unpublish_to_draft(self, request, queryset):
        updated = queryset.update(status=ContentStatus.DRAFT)
        for q in queryset:
            q.answer_versions.update(status=ContentStatus.DRAFT)
        self.message_user(
            request,
            f"{updated} question(s) and versions set to Draft.",
            level=messages.WARNING,
        )


@admin.register(AnswerVersion)
class AnswerVersionAdmin(admin.ModelAdmin):
    list_display = ("question", "profile", "status", "updated_at")
    list_filter = ("status", "profile")
    search_fields = ("question__text", "sample_response")
    actions = ["action_publish", "action_to_review", "action_to_draft"]

    @admin.action(description="Publish selected answer versions")
    def action_publish(self, request, queryset):
        updated = queryset.update(status=ContentStatus.PUBLISHED)
        self.message_user(request, f"{updated} version(s) published.", level=messages.SUCCESS)

    @admin.action(description="Move selected answer versions to Quality Check")
    def action_to_review(self, request, queryset):
        updated = queryset.update(status=ContentStatus.REVIEW)
        self.message_user(request, f"{updated} version(s) moved to Quality Check.", level=messages.INFO)

    @admin.action(description="Move selected answer versions to Draft")
    def action_to_draft(self, request, queryset):
        updated = queryset.update(status=ContentStatus.DRAFT)
        self.message_user(request, f"{updated} version(s) moved to Draft.", level=messages.WARNING)
