from django.test import TestCase
from django.db import IntegrityError
from apps.content.models import (
    Category,
    Company,
    Question,
    AnswerVersion,
    ContentStatus,
    AnswerProfile,
)
from apps.taxonomy.models import Role, CompanyType


class ContentModelsTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Behavioral", slug="behavioral")
        self.role = Role.objects.create(name="SDE Backend", slug="sde-backend")
        self.comp_type = CompanyType.objects.create(name="IT Services", slug="it-services")
        self.company = Company.objects.create(
            name="Tata Consultancy Services",
            slug="tcs",
            company_type=self.comp_type,
        )

    def test_common_question_properties(self):
        # A question with no company is COMMON
        q = Question.objects.create(
            text="Tell me about yourself.",
            category=self.category,
            role=self.role,
            company=None,
            status=ContentStatus.PUBLISHED,
        )
        self.assertTrue(q.is_common)
        self.assertEqual(q.candidate_reported_label, "")
        self.assertEqual(q.slug, "tell-me-about-yourself")

    def test_company_specific_question_properties(self):
        # A question with a company has candidate_reported_label
        q = Question.objects.create(
            text="Are you willing to work in night shifts?",
            category=self.category,
            company=self.company,
            status=ContentStatus.PUBLISHED,
        )
        self.assertFalse(q.is_common)
        self.assertEqual(q.candidate_reported_label, "Reported by candidates")

    def test_answer_version_unique_together_constraint(self):
        q = Question.objects.create(
            text="Describe a challenge you faced.",
            category=self.category,
            status=ContentStatus.DRAFT,
        )
        # Create fresher version
        AnswerVersion.objects.create(
            question=q,
            profile=AnswerProfile.FRESHER,
            sample_response="Fresher response sample",
            why_it_works="Honest tone",
            status=ContentStatus.DRAFT,
        )
        # Attempting to create duplicate fresher version for same question must raise IntegrityError
        with self.assertRaises(IntegrityError):
            AnswerVersion.objects.create(
                question=q,
                profile=AnswerProfile.FRESHER,
                sample_response="Duplicate fresher response",
                status=ContentStatus.DRAFT,
            )

    def test_star_method_fields(self):
        q = Question.objects.create(
            text="Give an example of resolving a team conflict.",
            category=self.category,
            is_star_method=True,
            status=ContentStatus.PUBLISHED,
        )
        version = AnswerVersion.objects.create(
            question=q,
            profile=AnswerProfile.EXPERIENCED,
            sample_response="Full response narrative",
            situation="Situation context",
            task="Task context",
            action="Action taken",
            result="Positive outcome",
            status=ContentStatus.PUBLISHED,
        )
        self.assertEqual(version.situation, "Situation context")
        self.assertEqual(version.result, "Positive outcome")
