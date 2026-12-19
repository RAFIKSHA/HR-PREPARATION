import hashlib
from django.db import models


def hash_ip(ip: str) -> str:
    """Hash IP address for GDPR-compliant privacy-preserving analytics."""
    if not ip:
        return ""
    return hashlib.sha256(ip.encode("utf-8")).hexdigest()[:16]


class SearchLog(models.Model):
    """Anonymous log of search terms and returned results count."""
    query = models.CharField(max_length=255, db_index=True)
    results_count = models.PositiveIntegerField(default=0)
    ip_hash = models.CharField(max_length=32, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Search Log"
        verbose_name_plural = "Search Logs"

    def __str__(self):
        return f"'{self.query}' ({self.results_count} results)"


class PageViewLog(models.Model):
    """Anonymous aggregate page view tracking."""
    path = models.CharField(max_length=500)
    question_slug = models.CharField(max_length=255, blank=True, db_index=True)
    role_slug = models.CharField(max_length=120, blank=True, db_index=True)
    ip_hash = models.CharField(max_length=32, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Page View Log"
        verbose_name_plural = "Page View Logs"

    def __str__(self):
        return f"{self.path} at {self.created_at}"


class CandidateProgress(models.Model):
    """
    Table 8: Candidate Progress — Tracks learned status, bookmarks, practice attempts,
    mock interview scores, and confidence ratings per candidate session key.
    """
    user_key = models.CharField(max_length=120, db_index=True)
    question = models.ForeignKey(
        "content.Question",
        on_delete=models.CASCADE,
        related_name="candidate_progress",
    )
    is_learned = models.BooleanField(default=False)
    is_bookmarked = models.BooleanField(default=False)
    practice_attempts = models.PositiveIntegerField(default=0)
    mock_score = models.PositiveSmallIntegerField(null=True, blank=True)
    confidence_rating = models.PositiveSmallIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Candidate Progress"
        verbose_name_plural = "Candidate Progress"
        constraints = [
            models.UniqueConstraint(
                fields=["user_key", "question"],
                name="unique_candidate_question_progress",
            )
        ]

    def __str__(self):
        return f"{self.user_key} -> {self.question_id} (learned={self.is_learned})"
