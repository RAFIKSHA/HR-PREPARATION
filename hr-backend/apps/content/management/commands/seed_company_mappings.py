"""
Ensure every single one of the 59 companies has relevant Master Questions mapped
via QuestionMapping (without duplicating any Master Questions!).
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from apps.content.models import (
    Company,
    Question,
    QuestionMapping,
    OccurrenceType,
)


COMMON_HR_SLUGS = [
    "tcs-tell-me-about-yourself",
    "tcs-what-is-your-biggest-strength",
    "tcs-what-is-your-weakness",
    "tcs-where-do-you-see-yourself-in-five-years",
    "tcs-tell-me-about-a-time-you-disagreed-with-a-teammate",
    "tcs-describe-a-time-you-met-a-tight-deadline",
    "tcs-tell-me-about-a-mistake-you-made",
    "why-are-you-looking-to-switch-jobs-right-now",
    "what-are-your-salary-expectations",
    "what-do-you-do-if-an-interviewer-asks-a-technical-question-you-do-not-know",
    "tcs-do-you-have-any-questions-for-us",
]

PUZZLE_SLUGS = [
    "classic-12-coins-3-weighings-puzzle",
    "classic-3-pancakes-2-minutes-flip-puzzle",
    "classic-3-coins-at-least-two-heads-probability",
    "classic-biased-coin-fair-50-50-flip",
    "classic-1000-wine-bottles-10-rats-puzzle",
    "classic-4-min-7-min-hourglass-9-minutes",
    "classic-5-pirates-100-gold-coins-puzzle",
    "classic-blindfolded-deck-flip-cards-puzzle",
]

TECH_CS_SLUGS = [
    "what-is-the-difference-between-a-process-and-a-thread",
    "explain-acid-properties-in-dbms-with-a-simple-real-world-example",
    "what-happens-when-you-type-a-url-in-the-browser-and-press-enter",
    "how-would-you-design-a-url-shortener-like-bitly",
    "what-is-sql-injection-and-how-do-you-prevent-it",
    "what-is-the-difference-between-overfitting-and-underfitting-in-machine-learning-and-how-do-y",
]

APTITUDE_SLUGS = [
    "a-shopkeeper-marks-an-item-40-above-cost-price-and-gives-a-20-discount-what-is-the-net-prof",
    "pipe-a-can-fill-a-tank-in-12-hours-and-pipe-b-can-fill-it-in-15-hours-if-both-are-opened-t",
    "a-train-150-m-long-passes-a-pole-in-15-seconds-and-another-train-of-the-same-length-coming",
    "in-how-many-ways-can-the-letters-of-the-word-leader-be-arranged",
    "all-pens-are-books-some-books-are-pencils-conclusions-i-some-pens-are-pencils-ii-some-book",
]

CORE_EMBEDDED_SLUG = "what-is-the-volatile-keyword-in-embedded-c-and-when-must-you-use-it"
CORE_MECH_SLUG = "what-is-the-difference-between-gdt-and-standard-tolerances-and-why-does-it-matter-in-manuf"
CORE_ELEC_SLUG = "what-is-power-factor-why-is-low-power-factor-a-problem-and-how-do-you-improve-it"
PM_SLUG = "how-do-you-prioritize-features-when-engineering-time-is-limited-and-multiple-stakeholders-"


class Command(BaseCommand):
    help = "Map every company across all 8 industries to its relevant Master Questions."

    @transaction.atomic
    def handle(self, *args, **options):
        today = timezone.now().date()
        q_by_slug = {q.slug: q for q in Question.objects.all()}
        companies = list(Company.objects.select_related("company_type").all())

        created = 0
        for comp in companies:
            ind_slug = comp.company_type.slug if comp.company_type else ""
            target_slugs = list(COMMON_HR_SLUGS)

            if ind_slug == "technology-and-product":
                target_slugs += TECH_CS_SLUGS + PUZZLE_SLUGS[:5] + [PM_SLUG]
                if comp.slug in {"amd", "apple", "intel", "nvidia", "qualcomm"}:
                    target_slugs.append(CORE_EMBEDDED_SLUG)
            elif ind_slug == "fintech-and-product":
                target_slugs += TECH_CS_SLUGS[:5] + PUZZLE_SLUGS[:5] + [PM_SLUG]
            elif ind_slug == "indian-it-and-consulting":
                target_slugs += APTITUDE_SLUGS + TECH_CS_SLUGS[:5] + PUZZLE_SLUGS[:4]
            elif ind_slug == "automotive-and-mobility":
                target_slugs += [CORE_EMBEDDED_SLUG, CORE_MECH_SLUG, CORE_ELEC_SLUG, TECH_CS_SLUGS[0], TECH_CS_SLUGS[2]] + APTITUDE_SLUGS[:3]
            elif ind_slug == "engineering-and-industrial":
                target_slugs += [CORE_ELEC_SLUG, CORE_MECH_SLUG, CORE_EMBEDDED_SLUG] + APTITUDE_SLUGS[:3]
            elif ind_slug in {"consulting", "finance"}:
                target_slugs += [PM_SLUG] + PUZZLE_SLUGS[:6] + APTITUDE_SLUGS + TECH_CS_SLUGS[:2]
            elif ind_slug == "healthcare-and-biotech":
                target_slugs += [CORE_EMBEDDED_SLUG, TECH_CS_SLUGS[0], TECH_CS_SLUGS[4], TECH_CS_SLUGS[5], PM_SLUG]

            for s in target_slugs:
                q = q_by_slug.get(s)
                if not q:
                    continue
                _, was_created = QuestionMapping.objects.get_or_create(
                    question=q,
                    company=comp,
                    role=None,
                    interview_round=q.interview_round,
                    defaults={
                        "occurrence_type": OccurrenceType.INDUSTRY_PRACTICE,
                        "last_reported_date": today,
                    },
                )
                if was_created:
                    created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Company mappings updated! Created {created} new mappings across {len(companies)} companies."
            )
        )
