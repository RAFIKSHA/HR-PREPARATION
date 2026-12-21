"""URL configuration for CodexPetra HR Portal."""
from django.contrib import admin
from django.http import JsonResponse
from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

admin.site.site_header = "CodexPetra HR Portal Admin"
admin.site.site_title = "CodexPetra HR"
admin.site.index_title = "Content & Editorial Operations"


def health_check(_request):
    return JsonResponse({"status": "ok", "service": "codexpetra-hr-backend"})


urlpatterns = [
    path("", health_check, name="root-health"),
    path("health/", health_check, name="health-check"),
    path("api/health/", health_check, name="api-health-check"),
    path("admin/", admin.site.urls),
    # OpenAPI Schema & Documentation
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
    # Application APIs
    path("api/", include("apps.content.urls")),
    path("api/", include("apps.taxonomy.urls")),
    path("api/analytics/", include("apps.analytics.urls")),
]
