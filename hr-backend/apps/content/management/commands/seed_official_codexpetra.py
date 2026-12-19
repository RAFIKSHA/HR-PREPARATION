"""
Seed command for the Official CodexPetra IT Services 240 Questions Catalog.
Includes all 8 companies: TCS, Infosys, Wipro, HCLTech, Cognizant, Accenture, Capgemini, Tech Mahindra (30 questions each).
Wipes old dummy questions so only genuine CodexPetra content remains.
All responses are formatted in crisp, human-like bullet points (•) in simple spoken English.
"""
import json
import os
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.taxonomy.models import CompanyType
from apps.content.models import (
    Category,
    Company,
    Question,
    AnswerVersion,
    ContentStatus,
    AnswerProfile,
)

CATALOG_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "company_data", "official_240_catalog.json")
)

COMPANY_METADATA = {
    "tcs": {
        "name": "Tata Consultancy Services (TCS)",
        "logo_url": "https://upload.wikimedia.org/wikipedia/commons/b/b1/Tata_Consultancy_Services_Logo.svg",
        "description": "Global IT consulting leader and flagship technology company of the Tata Group, hiring through NQT for Ninja, Digital, and Prime tracks.",
    },
    "infosys": {
        "name": "Infosys",
        "logo_url": "https://upload.wikimedia.org/wikipedia/commons/9/95/Infosys_logo.svg",
        "description": "Global information technology pioneer headquartered in Bengaluru, renowned for world-class fresher training at the Mysuru campus and C-LIFE values.",
    },
    "wipro": {
        "name": "Wipro",
        "logo_url": "https://upload.wikimedia.org/wikipedia/commons/a/a0/Wipro_Primary_Logo_Color_RGB.svg",
        "description": "Multinational IT consulting enterprise built on the 'Spirit of Wipro', prioritizing unyielding integrity, client success, and responsible governance.",
    },
    "hcltech": {
        "name": "HCLTech",
        "logo_url": "https://upload.wikimedia.org/wikipedia/commons/0/07/HCLTech_Logo.svg",
        "description": "Global technology company specializing in digital, engineering, and cloud services, with strong product engineering and R&D roots.",
    },
    "cognizant": {
        "name": "Cognizant",
        "logo_url": "https://upload.wikimedia.org/wikipedia/commons/2/23/Cognizant_logo_2022.svg",
        "description": "US-headquartered multinational IT consulting corporation with massive delivery hubs across India, hiring freshers through GenC, GenC Next, and Pro tracks.",
    },
    "accenture": {
        "name": "Accenture",
        "logo_url": "https://upload.wikimedia.org/wikipedia/commons/c/cd/Accenture.svg",
        "description": "Global professional services company leading in cloud, digital, and security transformations with core values centered on respect and client value.",
    },
    "capgemini": {
        "name": "Capgemini",
        "logo_url": "https://upload.wikimedia.org/wikipedia/commons/9/9d/Capgemini_201x_logo.svg",
        "description": "French multinational IT consulting enterprise headquartered in Paris, driven by seven core values including Honesty, Boldness, Freedom, and Modesty.",
    },
    "tech-mahindra": {
        "name": "Tech Mahindra",
        "logo_url": "https://upload.wikimedia.org/wikipedia/commons/8/8d/Tech_Mahindra_New_Logo.svg",
        "description": "Mahindra Group digital consulting and IT powerhouse, globally recognized for deep engineering expertise in telecommunications and 5G networks.",
    },
}


class Command(BaseCommand):
    help = "Seed official 240 questions from CodexPetra IT Services guide, replacing old content."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Starting Official CodexPetra 240 Questions Ingestion..."))

        if not os.path.exists(CATALOG_PATH):
            self.stderr.write(self.style.ERROR(f"Catalog JSON file not found at: {CATALOG_PATH}"))
            return

        with open(CATALOG_PATH, "r", encoding="utf-8") as f:
            catalog = json.load(f)

        # 1. REMOVE EVERYTHING ELSE: Wipe old answer versions and questions
        self.stdout.write("Wiping old questions and answer versions...")
        old_answers_count = AnswerVersion.objects.count()
        old_questions_count = Question.objects.count()
        AnswerVersion.objects.all().delete()
        Question.objects.all().delete()
        self.stdout.write(f"Cleared {old_questions_count} questions and {old_answers_count} answer versions.")

        # Remove non-IT services companies
        Company.objects.exclude(slug__in=COMPANY_METADATA.keys()).delete()
        self.stdout.write("Removed non-IT services company records.")

        # 2. Ensure CompanyType 'it-services'
        company_type, _ = CompanyType.objects.get_or_create(
            slug="it-services",
            defaults={
                "name": "IT Services / WITCH",
                "description": "Global Indian IT services and enterprise consulting firms.",
            },
        )

        # 3. Create or update the 8 official companies
        comp_objs = {}
        for slug, meta in COMPANY_METADATA.items():
            comp, _ = Company.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": meta["name"],
                    "company_type": company_type,
                    "logo_url": meta["logo_url"],
                    "description": meta["description"],
                },
            )
            comp_objs[slug] = comp

        self.stdout.write(self.style.SUCCESS(f"Configured all {len(comp_objs)} official companies."))

        # 4. Map Categories
        cat_objs = {c.slug: c for c in Category.objects.all()}

        # 5. Seed Questions and Answer Versions
        total_questions = 0
        total_answers = 0

        for q_data in catalog:
            cat = cat_objs.get(q_data["category"])
            if not cat:
                cat = cat_objs.get("career-goals-fit") or Category.objects.first()

            comp = comp_objs.get(q_data["company"])

            question = Question.objects.create(
                text=q_data["text"],
                slug=q_data["slug"],
                category=cat,
                company=comp,
                role=None,
                is_star_method=q_data.get("is_star_method", False),
                is_featured=q_data.get("is_featured", False),
                status=ContentStatus.PUBLISHED,
            )
            total_questions += 1

            star_dict = q_data.get("star_breakdown", {})

            for profile_key, ans_data in q_data["answers"].items():
                AnswerVersion.objects.create(
                    question=question,
                    profile=profile_key,
                    sample_response=ans_data["sample_response"],
                    situation=star_dict.get("situation", "") if profile_key == "fresher" else "",
                    task=star_dict.get("task", "") if profile_key == "fresher" else "",
                    action=star_dict.get("action", "") if profile_key == "fresher" else "",
                    result=star_dict.get("result", "") if profile_key == "fresher" else "",
                    key_points=ans_data.get("key_points", []),
                    why_it_works=ans_data.get("why_it_works", ""),
                    common_mistakes=ans_data.get("common_mistakes", []),
                    personalization_tips=ans_data.get("personalization_tips", ""),
                    status=ContentStatus.PUBLISHED,
                )
                total_answers += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully ingested {total_questions} Questions and {total_answers} Answer Versions!"
            )
        )
