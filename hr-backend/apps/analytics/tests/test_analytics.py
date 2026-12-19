from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from apps.analytics.models import SearchLog, PageViewLog


class AnalyticsAPITest(APITestCase):
    def test_track_search_logging(self):
        url = reverse("track-search")
        payload = {"query": "tell me about yourself", "results_count": 5}
        response = self.client.post(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        log = SearchLog.objects.first()
        self.assertIsNotNone(log)
        self.assertEqual(log.query, "tell me about yourself")
        self.assertEqual(log.results_count, 5)
        self.assertTrue(len(log.ip_hash) > 0)

    def test_track_pageview_logging(self):
        url = reverse("track-pageview")
        payload = {
            "path": "/questions/tell-me-about-yourself",
            "question_slug": "tell-me-about-yourself",
            "role_slug": "sde-backend",
        }
        response = self.client.post(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        log = PageViewLog.objects.first()
        self.assertIsNotNone(log)
        self.assertEqual(log.question_slug, "tell-me-about-yourself")
