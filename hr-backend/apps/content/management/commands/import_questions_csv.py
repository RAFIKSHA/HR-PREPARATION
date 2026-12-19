"""
Management command for bulk importing interview questions and answer versions from CSV.
Supports content operations workflow for Developer A / editorial team.

Usage:
    python manage.py import_questions_csv --file /path/to/questions.csv
"""
import csv
import json
from pathlib import Path
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils.text import slugify

from apps.content.models import (
    Category,
    Company,
    Question,
    AnswerVersion,
    ContentStatus,
    AnswerProfile,
)
from apps.taxonomy.models import Role


class Command(BaseCommand):
    help = "Bulk import questions and answer versions from a CSV file."

    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            type=str,
            required=True,
            help="Path to the CSV file to import.",
        )
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Validate and parse the CSV without saving records to the database.",
        )

    def parse_list_field(self, raw_value: str) -> list:
        if not raw_value:
            return []
        raw_value = raw_value.strip()
        if raw_value.startswith("[") and raw_value.endswith("]"):
            try:
                return json.loads(raw_value)
            except json.JSONDecodeError:
                pass
        # Fall back to semicolon or newline splitting
        delimiter = ";" if ";" in raw_value else "\n"
        return [item.strip() for item in raw_value.split(delimiter) if item.strip()]

    def handle(self, *args, **options):
        csv_path = Path(options["file"])
        dry_run = options["dry_run"]

        if not csv_path.exists():
            raise CommandError(f"File not found: {csv_path}")

        self.stdout.write(f"Reading CSV from {csv_path} (dry_run={dry_run})...")

        with open(csv_path, mode="r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        if not rows:
            self.stdout.write(self.style.WARNING("CSV file is empty."))
            return

        imported_questions = 0
        imported_versions = 0

        with transaction.atomic():
            for idx, row in enumerate(rows, start=1):
                q_text = row.get("question_text", "").strip()
                if not q_text:
                    self.stdout.write(self.style.WARNING(f"Row {idx}: Missing question_text, skipping."))
                    continue

                q_slug = row.get("question_slug", "").strip() or slugify(q_text)[:120]
                category_slug = row.get("category_slug", "").strip()
                role_slug = row.get("role_slug", "").strip()
                company_slug = row.get("company_slug", "").strip()

                try:
                    category = Category.objects.get(slug=category_slug)
                except Category.DoesNotExist:
                    raise CommandError(f"Row {idx}: Category with slug '{category_slug}' does not exist.")

                role = Role.objects.filter(slug=role_slug).first() if role_slug else None
                company = Company.objects.filter(slug=company_slug).first() if company_slug else None

                is_star = row.get("is_star_method", "").strip().lower() in ("true", "1", "yes")
                is_featured = row.get("is_featured", "").strip().lower() in ("true", "1", "yes")
                status_val = row.get("status", ContentStatus.DRAFT).strip().lower()
                if status_val not in dict(ContentStatus.choices):
                    status_val = ContentStatus.DRAFT

                if not dry_run:
                    question, created = Question.objects.update_or_create(
                        slug=q_slug,
                        defaults={
                            "text": q_text,
                            "category": category,
                            "role": role,
                            "company": company,
                            "is_star_method": is_star,
                            "is_featured": is_featured,
                            "status": status_val,
                        },
                    )
                    if created:
                        imported_questions += 1
                else:
                    question = None

                profile = row.get("profile", "").strip().lower()
                sample_resp = row.get("sample_response", "").strip()

                if profile and sample_resp:
                    if profile not in dict(AnswerProfile.choices):
                        self.stdout.write(
                            self.style.WARNING(
                                f"Row {idx}: Invalid profile '{profile}', skipping version."
                            )
                        )
                        continue

                    key_points = self.parse_list_field(row.get("key_points", ""))
                    common_mistakes = self.parse_list_field(row.get("common_mistakes", ""))
                    v_status = row.get("version_status", status_val).strip().lower()
                    if v_status not in dict(ContentStatus.choices):
                        v_status = status_val

                    if not dry_run and question:
                        AnswerVersion.objects.update_or_create(
                            question=question,
                            profile=profile,
                            defaults={
                                "sample_response": sample_resp,
                                "situation": row.get("situation", "").strip(),
                                "task": row.get("task", "").strip(),
                                "action": row.get("action", "").strip(),
                                "result": row.get("result", "").strip(),
                                "key_points": key_points,
                                "why_it_works": row.get("why_it_works", "").strip(),
                                "common_mistakes": common_mistakes,
                                "personalization_tips": row.get("personalization_tips", "").strip(),
                                "status": v_status,
                            },
                        )
                        imported_versions += 1

            if dry_run:
                self.stdout.write(self.style.SUCCESS(f"Dry-run passed: {len(rows)} rows validated."))
                transaction.set_rollback(True)
            else:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Import complete! {imported_questions} questions created/updated, "
                        f"{imported_versions} answer versions recorded."
                    )
                )
