from django.urls import path
from .views import (
    QuestionListView,
    QuestionDetailView,
    MockInterviewView,
    CategoryListView,
    CompanyListView,
    CompanyDetailView,
    SitemapDataView,
)

urlpatterns = [
    path("questions/", QuestionListView.as_view(), name="question-list"),
    path("questions/mock/", MockInterviewView.as_view(), name="question-mock"),
    path("questions/<slug:slug>/", QuestionDetailView.as_view(), name="question-detail"),
    path("categories/", CategoryListView.as_view(), name="category-list"),
    path("companies/", CompanyListView.as_view(), name="company-list"),
    path("companies/<slug:slug>/", CompanyDetailView.as_view(), name="company-detail"),
    path("sitemap/", SitemapDataView.as_view(), name="sitemap-data"),
]
