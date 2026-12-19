from django.test import TestCase, RequestFactory
from django.contrib.admin.sites import AdminSite
from django.contrib.messages.storage.fallback import FallbackStorage
from apps.content.admin import QuestionAdmin
from apps.content.models import Category, Question, AnswerVersion, ContentStatus, AnswerProfile


class MockUser:
    def has_perm(self, perm):
        return True


class QuestionAdminWorkflowTest(TestCase):
    def setUp(self):
        self.site = AdminSite()
        self.admin = QuestionAdmin(Question, self.site)
        self.factory = RequestFactory()
        self.category = Category.objects.create(name="Behavioral", slug="behavioral")

        self.question = Question.objects.create(
            text="How do you handle team feedback?",
            category=self.category,
            status=ContentStatus.DRAFT,
        )
        self.version = AnswerVersion.objects.create(
            question=self.question,
            profile=AnswerProfile.FRESHER,
            sample_response="Draft version response",
            status=ContentStatus.DRAFT,
        )

    def _prepare_request(self):
        request = self.factory.get("/")
        request.user = MockUser()
        # Attach message storage for message_user
        setattr(request, "session", {})
        messages = FallbackStorage(request)
        setattr(request, "_messages", messages)
        return request

    def test_workflow_submit_for_review(self):
        request = self._prepare_request()
        self.admin.action_submit_for_review(request, Question.objects.filter(id=self.question.id))

        self.question.refresh_from_db()
        self.assertEqual(self.question.status, ContentStatus.REVIEW)

    def test_workflow_publish_with_versions(self):
        request = self._prepare_request()
        self.admin.action_publish_with_versions(request, Question.objects.filter(id=self.question.id))

        self.question.refresh_from_db()
        self.version.refresh_from_db()
        self.assertEqual(self.question.status, ContentStatus.PUBLISHED)
        self.assertEqual(self.version.status, ContentStatus.PUBLISHED)

    def test_workflow_unpublish_to_draft(self):
        # Set to published first
        self.question.status = ContentStatus.PUBLISHED
        self.question.save()
        self.version.status = ContentStatus.PUBLISHED
        self.version.save()

        request = self._prepare_request()
        self.admin.action_unpublish_to_draft(request, Question.objects.filter(id=self.question.id))

        self.question.refresh_from_db()
        self.version.refresh_from_db()
        self.assertEqual(self.question.status, ContentStatus.DRAFT)
        self.assertEqual(self.version.status, ContentStatus.DRAFT)
