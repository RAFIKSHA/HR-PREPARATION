from django.urls import path
from .views import TrackSearchView, TrackPageView, CandidateProgressView

urlpatterns = [
    path("search/", TrackSearchView.as_view(), name="track-search"),
    path("pageview/", TrackPageView.as_view(), name="track-pageview"),
    path("progress/", CandidateProgressView.as_view(), name="candidate-progress"),
]
