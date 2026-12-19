"""
Duplicate Detection & Master Question Mapping Engine.
Ensures each unique question is stored once in Master Questions and linked
to multiple companies, roles, interview rounds, and provenance resources via QuestionMapping.
"""
import re
from difflib import SequenceMatcher
from django.utils import timezone
from django.utils.text import slugify
from .models import Question, QuestionMapping, ContentStatus, OccurrenceType


# Company-specific question stems whose evaluation intent differs per company
COMPANY_INTENT_MARKERS = [
    "why this company",
    "what do you know about",
    "value do you relate",
    "spirit of wipro",
    "c-life",
    "genc",
    "ninja",
    "digital and prime",
    "tata group",
]


def normalize_question_text(text: str) -> str:
    """
    Produce a canonical lowercase string stripped of punctuation and extra whitespace
    for fast exact & near-duplicate detection.
    """
    cleaned = text.lower().strip()
    cleaned = re.sub(r'[^a-z0-9\s]', ' ', cleaned)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned


def is_company_intent_specific(norm_text: str, company_names: list[str] | None = None) -> bool:
    """
    Never merge questions if their evaluation intent is tied to a specific company
    (e.g., 'Why TCS?' vs 'Why Google?').
    """
    for marker in COMPANY_INTENT_MARKERS:
        if marker in norm_text:
            return True
    if norm_text.startswith("why ") and len(norm_text.split()) <= 4:
        return True
    if company_names:
        for cname in company_names:
            c_low = cname.lower()
            if c_low and c_low in norm_text:
                return True
    return False


def find_matching_master_question(text: str, threshold: float = 0.88) -> Question | None:
    """
    Check if an identical or substantially similar Master Question already exists.
    Uses exact normalized match first, then SequenceMatcher similarity.
    """
    norm = normalize_question_text(text)

    # 1. Exact normalized match
    exact = Question.objects.filter(normalized_text=norm).first()
    if exact:
        return exact

    # Guardrail: Never auto-merge company-specific intent questions
    if is_company_intent_specific(norm):
        return None

    # 2. Near-duplicate check across existing Master Questions
    # Filter candidates with similar word count to keep comparison fast
    word_count = len(norm.split())
    candidates = Question.objects.only("id", "text", "normalized_text")
    for cand in candidates:
        cand_norm = cand.normalized_text or normalize_question_text(cand.text)
        if abs(len(cand_norm.split()) - word_count) > 4:
            continue
        if is_company_intent_specific(cand_norm):
            continue
        ratio = SequenceMatcher(None, norm, cand_norm).ratio()
        if ratio >= threshold:
            return cand

    return None


def upsert_master_question_with_mapping(
    *,
    text: str,
    category,
    subcategory: str = "",
    interview_round: str = "hr",
    difficulty: str = "medium",
    question_type: str = OccurrenceType.INDUSTRY_PRACTICE,
    experience_level: str = "both",
    is_star_method: bool = False,
    is_featured: bool = False,
    company=None,
    role=None,
    source=None,
    slug_hint: str = "",
) -> tuple[Question, bool]:
    """
    Find an existing Master Question (via deduplication) or create a new one,
    then attach a QuestionMapping for the given company, role, round, and source.
    """
    existing = find_matching_master_question(text)
    created = False

    if existing:
        master = existing
        # If this question is now associated with multiple companies, mark it common
        if master.company is not None and company is not None and master.company_id != company.id:
            master.company = None
            master.save(update_fields=["company", "updated_at"])
    else:
        base_slug = slug_hint or slugify(text)[:100].strip("-")
        slug = base_slug
        counter = 1
        while Question.objects.filter(slug=slug).exists():
            slug = f"{base_slug[:90]}-{counter}"
            counter += 1

        master = Question.objects.create(
            text=text,
            normalized_text=normalize_question_text(text),
            slug=slug,
            category=category,
            subcategory=subcategory,
            interview_round=interview_round,
            difficulty=difficulty,
            question_type=question_type,
            experience_level=experience_level,
            role=role,
            company=company,
            is_star_method=is_star_method,
            is_featured=is_featured,
            status=ContentStatus.PUBLISHED,
            last_verified=timezone.now().date(),
        )
        created = True

    # Always create/update the QuestionMapping link
    QuestionMapping.objects.get_or_create(
        question=master,
        company=company,
        role=role,
        interview_round=interview_round,
        defaults={
            "source": source,
            "occurrence_type": question_type,
            "last_reported_date": timezone.now().date(),
        },
    )

    return master, created
