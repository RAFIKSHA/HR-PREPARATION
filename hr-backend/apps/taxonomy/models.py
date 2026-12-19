from django.db import models
from django.utils.text import slugify


class ExperienceLevel(models.TextChoices):
    FRESHER = "fresher", "Fresher / Entry-Level"
    MID = "mid", "Mid-Level (2-5 yrs)"
    SENIOR = "senior", "Senior / Lead (5+ yrs)"
    ALL = "all", "All Experience Levels"


class Role(models.Model):
    """
    Table 3: Roles — Core job role taxonomy across industries.
    """
    name = models.CharField(max_length=100, unique=True, help_text="Human-readable role title.")
    slug = models.SlugField(max_length=120, unique=True, help_text="SEO-friendly URL identifier.")
    industry = models.CharField(max_length=100, default="Technology & Engineering", blank=True)
    description = models.TextField(blank=True, help_text="Brief description for role landing page.")
    required_skills = models.JSONField(default=list, blank=True, help_text="Core skills required for this role.")
    experience_level = models.CharField(
        max_length=20,
        choices=ExperienceLevel.choices,
        default=ExperienceLevel.ALL,
    )
    technical_competencies = models.JSONField(default=list, blank=True, help_text="Key technical interview topics.")
    order = models.PositiveSmallIntegerField(default=0, help_text="Display order in filters.")
    is_active = models.BooleanField(default=True, help_text="Whether this role is visible.")

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Role"
        verbose_name_plural = "Roles"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class CompanyType(models.Model):
    """
    Industry / sector classification of companies
    (e.g., Technology & Product, Fintech, Indian IT & Consulting, Automotive & Mobility, Engineering, Consulting, Finance, Healthcare).
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Company Type"
        verbose_name_plural = "Company Types"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
