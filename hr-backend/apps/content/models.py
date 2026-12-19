from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class ContentStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    REVIEW = "review", "Quality Check"
    PUBLISHED = "published", "Published"


class AnswerProfile(models.TextChoices):
    FRESHER = "fresher", "Fresher"
    EXPERIENCED = "experienced", "Experienced"
    TECHNICAL = "technical", "Technical"
    SIMPLE = "simple", "Simple English"
    PROFESSIONAL = "professional", "Professional"
    INTERNSHIP = "internship", "Internship"


class DifficultyLevel(models.TextChoices):
    EASY = "easy", "Easy"
    MEDIUM = "medium", "Medium"
    HARD = "hard", "Hard"
    EXPERT = "expert", "Expert"


class InterviewRound(models.TextChoices):
    HR = "hr", "HR Interview"
    BEHAVIORAL = "behavioral", "Behavioral"
    APTITUDE = "aptitude", "Aptitude"
    PUZZLE = "puzzle", "Puzzles & Reasoning"
    TECHNICAL = "technical", "Technical"
    SYSTEM_DESIGN = "system_design", "System Design"
    MANAGERIAL = "managerial", "Managerial"


class OccurrenceType(models.TextChoices):
    OFFICIAL = "official", "Official Company Resource"
    CANDIDATE_REPORTED = "candidate_reported", "Reported by Candidates"
    INDUSTRY_PRACTICE = "industry_practice", "Common Industry Practice"
    PRACTICE = "practice", "Additional Practice"


class ReliabilityClass(models.TextChoices):
    VERIFIED_OFFICIAL = "verified_official", "Verified Official Source"
    CREDIBLE_COMMUNITY = "credible_community", "Credible Community Report"
    CURATED_PRACTICE = "curated_practice", "Curated Practice Material"


class Category(models.Model):
    """Question category (e.g., HR, Behavioral, Aptitude, Puzzles, Technical)."""
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Company(models.Model):
    """
    Table 2: Companies — Full company intelligence profile organized by industry.
    """
    name = models.CharField(max_length=150, unique=True)
    slug = models.SlugField(max_length=180, unique=True)
    company_type = models.ForeignKey(
        "taxonomy.CompanyType",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="companies",
    )
    industry = models.CharField(max_length=120, default="Technology & IT", blank=True)
    logo_url = models.URLField(blank=True, help_text="Public logo image URL or CDN link")
    website = models.URLField(blank=True, help_text="Official company website")
    careers_url = models.URLField(blank=True, help_text="Official company careers & interview page")
    description = models.TextField(blank=True, help_text="Company introduction & overview")
    business_model = models.TextField(blank=True, help_text="How the company creates value")
    products_services = models.JSONField(default=list, blank=True)
    major_technologies = models.JSONField(default=list, blank=True)
    company_values = models.JSONField(default=list, blank=True)
    work_culture = models.TextField(blank=True, help_text="Work culture notes from verified sources")
    interview_stages = models.JSONField(default=list, blank=True, help_text="Typical hiring stages (verify on careers page)")
    aptitude_pattern = models.TextField(blank=True, help_text="Commonly reported aptitude/assessment pattern")
    questions_to_ask = models.JSONField(default=list, blank=True, help_text="Smart questions candidates can ask interviewers")
    prep_resources = models.JSONField(default=list, blank=True, help_text="List of {title, url, type}")
    last_verified = models.DateField(default=timezone.now)

    class Meta:
        ordering = ["name"]
        verbose_name = "Company"
        verbose_name_plural = "Companies"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Resource(models.Model):
    """
    Table 6: Resources — Provenance & source tracking for interview data.
    """
    source_name = models.CharField(max_length=180)
    source_url = models.URLField(max_length=500, blank=True)
    source_type = models.CharField(
        max_length=30,
        choices=OccurrenceType.choices,
        default=OccurrenceType.INDUSTRY_PRACTICE,
    )
    company = models.ForeignKey(
        Company,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="resources",
    )
    publication_date = models.DateField(null=True, blank=True)
    access_date = models.DateField(default=timezone.now)
    reliability_classification = models.CharField(
        max_length=30,
        choices=ReliabilityClass.choices,
        default=ReliabilityClass.CREDIBLE_COMMUNITY,
    )

    class Meta:
        ordering = ["-access_date", "source_name"]
        verbose_name = "Resource"
        verbose_name_plural = "Resources"

    def __str__(self):
        return f"{self.source_name} ({self.get_source_type_display()})"


class Question(models.Model):
    """
    Table 1: Master Questions — Deduplicated central question store.
    Each unique question is stored once and linked to multiple companies/roles via QuestionMapping.
    """
    text = models.CharField(max_length=500, help_text="The exact interview question text")
    normalized_text = models.CharField(
        max_length=500,
        blank=True,
        db_index=True,
        help_text="Normalized canonical text used for duplicate detection",
    )
    slug = models.SlugField(
        max_length=550,
        unique=True,
        help_text="SEO-friendly URL slug (e.g., 'tell-me-about-yourself')",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="questions",
    )
    subcategory = models.CharField(max_length=120, blank=True, db_index=True)
    interview_round = models.CharField(
        max_length=30,
        choices=InterviewRound.choices,
        default=InterviewRound.HR,
        db_index=True,
    )
    difficulty = models.CharField(
        max_length=20,
        choices=DifficultyLevel.choices,
        default=DifficultyLevel.MEDIUM,
        db_index=True,
    )
    question_type = models.CharField(
        max_length=30,
        choices=OccurrenceType.choices,
        default=OccurrenceType.INDUSTRY_PRACTICE,
        db_index=True,
    )
    experience_level = models.CharField(
        max_length=20,
        default="both",
        help_text="fresher, experienced, or both",
        db_index=True,
    )
    role = models.ForeignKey(
        "taxonomy.Role",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="questions",
        help_text="Primary role specialization (additional roles linked via QuestionMapping).",
    )
    company = models.ForeignKey(
        Company,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="questions",
        help_text="Leave empty for COMMON questions. Additional companies linked via QuestionMapping.",
    )
    is_star_method = models.BooleanField(
        default=False,
        help_text="Whether this question is structured for the STAR answering method.",
    )
    is_featured = models.BooleanField(
        default=False,
        help_text="Featured on homepage quick-start cards.",
    )
    status = models.CharField(
        max_length=20,
        choices=ContentStatus.choices,
        default=ContentStatus.DRAFT,
        db_index=True,
    )
    last_verified = models.DateField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_featured", "-created_at"]
        verbose_name = "Question"
        verbose_name_plural = "Questions"

    def __str__(self):
        return self.text

    @property
    def is_common(self) -> bool:
        return self.company is None

    @property
    def candidate_reported_label(self) -> str:
        return "Reported by candidates" if self.company else ""

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.text)[:100].strip("-")
            self.slug = base_slug
        if not self.normalized_text:
            import re
            self.normalized_text = re.sub(r'[^a-z0-9\s]', '', self.text.lower()).strip()
        super().save(*args, **kwargs)


class QuestionMapping(models.Model):
    """
    Table 4: Question Mapping — Many-to-Many bridge connecting Master Questions
    with multiple Companies, Roles, Interview Rounds, and Provenance Sources.
    """
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="mappings",
    )
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="question_mappings",
    )
    role = models.ForeignKey(
        "taxonomy.Role",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="question_mappings",
    )
    interview_round = models.CharField(
        max_length=30,
        choices=InterviewRound.choices,
        default=InterviewRound.HR,
    )
    source = models.ForeignKey(
        Resource,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="question_mappings",
    )
    occurrence_type = models.CharField(
        max_length=30,
        choices=OccurrenceType.choices,
        default=OccurrenceType.CANDIDATE_REPORTED,
    )
    last_reported_date = models.DateField(default=timezone.now)

    class Meta:
        verbose_name = "Question Mapping"
        verbose_name_plural = "Question Mappings"
        constraints = [
            models.UniqueConstraint(
                fields=["question", "company", "role", "interview_round"],
                name="unique_question_company_role_round_mapping",
            )
        ]

    def __str__(self):
        comp = self.company.name if self.company else "Common"
        role = self.role.name if self.role else "All Roles"
        return f"{self.question.text[:35]} -> {comp} / {role} ({self.interview_round})"


class AnswerVersion(models.Model):
    """
    Table 5: Answers — 6 realistic answer versions per Master Question
    with keywords, speaking guidance, faster puzzle approaches, and follow-ups.
    """
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="answer_versions",
    )
    profile = models.CharField(
        max_length=20,
        choices=AnswerProfile.choices,
        help_text="The target persona profile for this response.",
    )
    sample_response = models.TextField(
        help_text="Simple, natural, conversational response.",
    )
    situation = models.TextField(blank=True, help_text="STAR: Situation context")
    task = models.TextField(blank=True, help_text="STAR: Task or objective")
    action = models.TextField(blank=True, help_text="STAR: Specific action taken")
    result = models.TextField(blank=True, help_text="STAR: Measurable result or lesson learned")

    key_points = models.JSONField(default=list, blank=True)
    keywords = models.JSONField(default=list, blank=True, help_text="Natural industry keywords to include")
    why_it_works = models.TextField(blank=True)
    common_mistakes = models.JSONField(default=list, blank=True)
    personalization_tips = models.TextField(blank=True)
    speaking_guidance = models.TextField(blank=True, help_text="How to start, pace, and close confidently")
    faster_approach = models.TextField(blank=True, help_text="Shortcut or optimal approach for puzzles/aptitude")
    follow_up_questions = models.JSONField(default=list, blank=True, help_text="Likely follow-up questions interviewers ask")
    status = models.CharField(
        max_length=20,
        choices=ContentStatus.choices,
        default=ContentStatus.DRAFT,
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["profile"]
        verbose_name = "Answer Version"
        verbose_name_plural = "Answer Versions"
        constraints = [
            models.UniqueConstraint(
                fields=["question", "profile"],
                name="unique_question_profile_version",
            )
        ]

    def __str__(self):
        return f"{self.question.text[:30]}... [{self.get_profile_display()}]"
