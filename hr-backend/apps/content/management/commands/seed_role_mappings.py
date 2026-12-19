"""
Populate accurate QuestionMapping entries for all 24 Roles so clicking any Role
pill returns strictly relevant technical, aptitude, puzzle, and HR/behavioral questions.
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from apps.taxonomy.models import Role
from apps.content.models import Question, QuestionMapping, InterviewRound, OccurrenceType


class Command(BaseCommand):
    help = "Map all 24 roles to their relevant Master Questions."

    @transaction.atomic
    def handle(self, *args, **options):
        today = timezone.now().date()
        roles = {r.slug: r for r in Role.objects.all()}
        questions = list(Question.objects.select_related("category").all())

        # Common HR & Behavioral & Puzzle & Aptitude questions apply to all roles
        common_rounds = {InterviewRound.HR, InterviewRound.BEHAVIORAL, InterviewRound.PUZZLE, InterviewRound.APTITUDE}

        software_roles = {"sde-backend", "frontend-developer", "full-stack-engineer", "qa-sdet", "cloud-devops", "cloud-engineer", "cybersecurity-engineer"}
        core_mech_elec_roles = {"mechanical-engineer", "design-engineer", "electrical-engineer", "embedded-engineer", "graduate-engineer-trainee"}
        data_ai_roles = {"ml-engineer", "data-scientist", "data-analyst"}
        business_roles = {"product-manager", "business-analyst-apm", "project-manager", "consulting", "operations-manager", "finance", "sales-and-marketing", "hr-talent", "research-and-development"}

        created = 0
        for q in questions:
            sub = (q.subcategory or "").lower()
            target_roles = set()

            if q.interview_round in common_rounds and q.company is None:
                # Common HR, Behavioral, Puzzles, Aptitude -> relevant to all roles
                target_roles.update(roles.keys())
            elif q.company is not None and q.company.slug in {"tcs", "infosys", "wipro", "hcltech", "cognizant", "accenture", "capgemini", "tech-mahindra"}:
                # IT services company questions -> Software, GET, QA, BA, Data Analyst
                target_roles.update({"sde-backend", "graduate-engineer-trainee", "qa-sdet", "business-analyst-apm", "data-analyst", "cloud-devops"})
            elif q.interview_round in {InterviewRound.TECHNICAL, InterviewRound.SYSTEM_DESIGN}:
                if any(k in sub for k in ["operating", "dbms", "network", "system design", "security"]):
                    target_roles.update(software_roles)
                    if "operating" in sub or "network" in sub:
                        target_roles.add("embedded-engineer")
                if "machine learning" in sub or "ai" in sub:
                    target_roles.update(data_ai_roles | {"research-and-development"})
                if "embedded" in sub:
                    target_roles.update({"embedded-engineer", "electrical-engineer", "research-and-development"})
                if "mechanical" in sub or "design" in sub:
                    target_roles.update({"mechanical-engineer", "design-engineer", "graduate-engineer-trainee"})
                if "electrical" in sub:
                    target_roles.update({"electrical-engineer", "graduate-engineer-trainee", "operations-manager"})
                if "product" in sub or "business" in sub:
                    target_roles.update(business_roles)

            for r_slug in target_roles:
                role = roles.get(r_slug)
                if role:
                    _, was_created = QuestionMapping.objects.get_or_create(
                        question=q,
                        company=None,
                        role=role,
                        interview_round=q.interview_round,
                        defaults={
                            "occurrence_type": OccurrenceType.INDUSTRY_PRACTICE,
                            "last_reported_date": today,
                        },
                    )
                    if was_created:
                        created += 1

        self.stdout.write(self.style.SUCCESS(f"Role mapping complete! Created {created} new role-question mappings."))
