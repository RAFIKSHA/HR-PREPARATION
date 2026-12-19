"""
Shared helper for seeding department-wise interview questions cleanly without code duplication.
"""
from django.utils import timezone
from apps.taxonomy.models import Role
from apps.content.models import (
    Category,
    Company,
    Question,
    QuestionMapping,
    AnswerVersion,
    ContentStatus,
    AnswerProfile,
    OccurrenceType,
)
from apps.content.deduplication import upsert_master_question_with_mapping


def seed_department_batch(items: list[tuple]) -> int:
    """
    Seed a batch of department tuples:
    (text, cat_slug, subcat, round_type, diff, kw, fresher, exp, comp_slugs, role_slugs)
    Returns number of newly created Master Questions.
    """
    today = timezone.now().date()
    cat_map = {c.slug: c for c in Category.objects.all()}
    comp_map = {c.slug: c for c in Company.objects.all()}
    role_map = {r.slug: r for r in Role.objects.all()}
    default_cat = cat_map.get("technical-problem-solving") or Category.objects.first()

    created_count = 0
    for item in items:
        text, cat_slug, subcat, round_type, diff, kw, fresher, exp, comp_slugs, role_slugs = item
        cat = cat_map.get(cat_slug) or default_cat

        master, was_created = upsert_master_question_with_mapping(
            text=text,
            category=cat,
            subcategory=subcat,
            interview_round=round_type,
            difficulty=diff,
            question_type=OccurrenceType.INDUSTRY_PRACTICE,
            experience_level="both",
            is_star_method=False,
            is_featured=False,
            company=None,
            role=None,
        )
        if was_created:
            created_count += 1

        for cs in comp_slugs:
            comp = comp_map.get(cs)
            if comp:
                QuestionMapping.objects.get_or_create(
                    question=master,
                    company=comp,
                    role=None,
                    interview_round=round_type,
                    defaults={"occurrence_type": OccurrenceType.INDUSTRY_PRACTICE, "last_reported_date": today},
                )

        for rs in role_slugs:
            role = role_map.get(rs)
            if role:
                QuestionMapping.objects.get_or_create(
                    question=master,
                    company=None,
                    role=role,
                    interview_round=round_type,
                    defaults={"occurrence_type": OccurrenceType.INDUSTRY_PRACTICE, "last_reported_date": today},
                )

        profile_map = {
            AnswerProfile.FRESHER: fresher,
            AnswerProfile.EXPERIENCED: exp,
            AnswerProfile.TECHNICAL: exp,
            AnswerProfile.SIMPLE: fresher,
            AnswerProfile.PROFESSIONAL: exp,
            AnswerProfile.INTERNSHIP: fresher,
        }
        for prof, resp in profile_map.items():
            AnswerVersion.objects.update_or_create(
                question=master,
                profile=prof,
                defaults={
                    "sample_response": resp,
                    "key_points": kw[:4],
                    "keywords": kw,
                    "why_it_works": "Short, clear spoken English with exact domain keywords and a practical point.",
                    "common_mistakes": ["Memorizing textbook lines", "Skipping the real-world use case"],
                    "personalization_tips": "Tie this to a lab, project, or task you actually worked on.",
                    "speaking_guidance": "Give the 1-line core idea first, then 2 crisp points, and keep it under 60 seconds.",
                    "status": ContentStatus.PUBLISHED,
                },
            )

    return created_count
