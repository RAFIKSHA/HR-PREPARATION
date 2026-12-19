from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.content.models import (
    Category,
    Company,
    Question,
    AnswerVersion,
    ContentStatus,
    AnswerProfile,
)
from apps.taxonomy.models import Role, CompanyType


class ContentAPITest(APITestCase):
    def setUp(self):
        self.cat_behavioral = Category.objects.create(name="Behavioral", slug="behavioral")
        self.cat_intro = Category.objects.create(name="Introductions", slug="introductions")

        self.role_sde = Role.objects.create(name="SDE", slug="sde")
        self.role_qa = Role.objects.create(name="QA", slug="qa")

        self.comp_type = CompanyType.objects.create(name="IT Services", slug="it-services")
        self.company_tcs = Company.objects.create(
            name="TCS", slug="tcs", company_type=self.comp_type
        )

        # 1. Published common question
        self.q_published_common = Question.objects.create(
            text="Tell me about yourself.",
            slug="tell-me-about-yourself",
            category=self.cat_intro,
            role=self.role_sde,
            company=None,
            is_star_method=False,
            is_featured=True,
            status=ContentStatus.PUBLISHED,
        )
        # Published version
        self.v_pub_fresher = AnswerVersion.objects.create(
            question=self.q_published_common,
            profile=AnswerProfile.FRESHER,
            sample_response="Hello, I am a fresher engineer.",
            status=ContentStatus.PUBLISHED,
        )
        # Draft version under published question (should be hidden in public API!)
        self.v_draft_experienced = AnswerVersion.objects.create(
            question=self.q_published_common,
            profile=AnswerProfile.EXPERIENCED,
            sample_response="Draft experienced response not ready for public eyes.",
            status=ContentStatus.DRAFT,
        )

        # 2. Published company-specific question with STAR
        self.q_published_tcs = Question.objects.create(
            text="How do you handle rotational night shifts at TCS?",
            slug="night-shifts-tcs",
            category=self.cat_behavioral,
            role=None,
            company=self.company_tcs,
            is_star_method=True,
            is_featured=False,
            status=ContentStatus.PUBLISHED,
        )
        AnswerVersion.objects.create(
            question=self.q_published_tcs,
            profile=AnswerProfile.FRESHER,
            sample_response="I am fully comfortable with shifts.",
            status=ContentStatus.PUBLISHED,
        )

        # 3. Draft question (must be hidden everywhere in public API)
        self.q_draft = Question.objects.create(
            text="Secret internal question still in draft.",
            slug="secret-draft-question",
            category=self.cat_behavioral,
            status=ContentStatus.DRAFT,
        )
        AnswerVersion.objects.create(
            question=self.q_draft,
            profile=AnswerProfile.FRESHER,
            sample_response="Draft response.",
            status=ContentStatus.DRAFT,
        )

        # 4. In-Review question (must be hidden in public API)
        self.q_review = Question.objects.create(
            text="Review question under quality check.",
            slug="review-question",
            category=self.cat_behavioral,
            status=ContentStatus.REVIEW,
        )

    def test_published_only_rule_in_list_api(self):
        """Test that ONLY status=published questions are returned in public list."""
        url = reverse("question-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        slugs = [q["slug"] for q in response.data["results"]]
        self.assertIn("tell-me-about-yourself", slugs)
        self.assertIn("night-shifts-tcs", slugs)
        self.assertNotIn("secret-draft-question", slugs)
        self.assertNotIn("review-question", slugs)

    def test_published_only_rule_in_detail_api(self):
        """Test that draft or review questions return 404 on detail endpoint."""
        url = reverse("question-detail", kwargs={"slug": "secret-draft-question"})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

        url_rev = reverse("question-detail", kwargs={"slug": "review-question"})
        response_rev = self.client.get(url_rev)
        self.assertEqual(response_rev.status_code, status.HTTP_404_NOT_FOUND)

    def test_answer_versions_filter_published_only(self):
        """Test that draft versions under a published question are excluded from detail view."""
        url = reverse("question-detail", kwargs={"slug": "tell-me-about-yourself"})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        versions = response.data["answer_versions"]
        profiles = [v["profile"] for v in versions]
        self.assertIn(AnswerProfile.FRESHER, profiles)
        self.assertNotIn(AnswerProfile.EXPERIENCED, profiles)  # Draft version hidden

    def test_category_filter(self):
        url = reverse("question-list")
        response = self.client.get(url, {"category": "introductions"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        slugs = [q["slug"] for q in response.data["results"]]
        self.assertIn("tell-me-about-yourself", slugs)
        self.assertNotIn("night-shifts-tcs", slugs)

    def test_role_filter(self):
        url = reverse("question-list")
        response = self.client.get(url, {"role": "sde"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        slugs = [q["slug"] for q in response.data["results"]]
        self.assertIn("tell-me-about-yourself", slugs)
        self.assertNotIn("night-shifts-tcs", slugs)

    def test_company_filter_and_reported_label(self):
        url = reverse("question-list")
        response = self.client.get(url, {"company": "tcs"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 1)
        item = response.data["results"][0]
        self.assertEqual(item["slug"], "night-shifts-tcs")
        self.assertEqual(item["candidate_reported_label"], "Reported by candidates")
        self.assertFalse(item["is_common"])

    def test_is_common_filter(self):
        url = reverse("question-list")
        response = self.client.get(url, {"is_common": "true"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        for item in response.data["results"]:
            self.assertTrue(item["is_common"])

    def test_search_filter(self):
        url = reverse("question-list")
        response = self.client.get(url, {"search": "night shifts"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        slugs = [q["slug"] for q in response.data["results"]]
        self.assertIn("night-shifts-tcs", slugs)
        self.assertNotIn("tell-me-about-yourself", slugs)

    def test_sitemap_endpoint(self):
        url = reverse("sitemap-data")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        q_slugs = [item["slug"] for item in response.data["questions"]]
        self.assertIn("tell-me-about-yourself", q_slugs)
        self.assertNotIn("secret-draft-question", q_slugs)
