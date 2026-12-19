"""
Populate 'Conflict & Failure' and 'Situational & Scenario Judgment' categories
so every category on the homepage has rich, simple-English, keyword-backed questions
across all 6 profiles and mapped to companies & roles.
"""
from django.core.management.base import BaseCommand
from django.db import transaction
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
    DifficultyLevel,
    InterviewRound,
    OccurrenceType,
)
from apps.content.deduplication import upsert_master_question_with_mapping


CONFLICT_FAILURE_KEYWORDS = ["conflict", "disagree", "fail", "mistake", "wrong decision", "feedback", "difficult person"]

NEW_QUESTIONS = [
    # --- CONFLICT & FAILURE ---
    {
        "text": "Tell me about a time your manager or teammate rejected your idea. How did you handle it?",
        "category": "conflict-failure",
        "subcategory": "Idea Rejection & Ego",
        "interview_round": InterviewRound.BEHAVIORAL,
        "difficulty": DifficultyLevel.MEDIUM,
        "is_star_method": True,
        "keywords": ["listen first", "data", "no ego", "team goal", "lesson"],
        "fresher": "• Situation: In our college project, I wanted to build a custom login system, but my team preferred using a ready library.\n• Task: We needed to pick one fast without delaying the build.\n• Action: I listened to their timeline concern, agreed with the team decision, and helped integrate the library.\n• Result: We finished two days early, and I learned that shipping on time matters more than my personal preference.",
        "experienced": "• Situation: I proposed rewriting a slow service in Go, while my tech lead wanted to optimize our existing Java service.\n• Task: Align on the safest path before the quarterly release.\n• Action: I accepted the lead's call without ego, profiled the Java bottlenecks, and shipped the optimization.\n• Result: Latency dropped by 35% with zero migration risk, strengthening trust with my lead.",
        "speaking_guidance": "Show zero ego. Employers love people who can disagree respectfully and then commit fully to the final decision.",
        "follow_ups": ["What if you still strongly believed their choice would fail?"],
    },
    {
        "text": "Tell me about a time you took ownership of a mistake that someone else or the whole team made.",
        "category": "conflict-failure",
        "subcategory": "Accountability",
        "interview_round": InterviewRound.BEHAVIORAL,
        "difficulty": DifficultyLevel.MEDIUM,
        "is_star_method": True,
        "keywords": ["ownership", "no blame", "root cause", "fix first", "checklist"],
        "fresher": "• Situation: During our lab demo, a config file was missing and our app failed to start.\n• Task: Fix it fast without blaming the teammate who pushed last.\n• Action: I told the evaluator I would fix it, pulled the backup config, and got the app running in 5 minutes.\n• Result: We passed the demo and added a shared pre-demo checklist for the whole group.",
        "experienced": "• Situation: A broken migration slipped into staging because two PRs conflicted.\n• Task: Unblock QA immediately instead of pointing fingers.\n• Action: I owned the rollback, coordinated with the other engineer, and added a CI migration check.\n• Result: QA resumed within 20 minutes and the issue never repeated.",
        "speaking_guidance": "Keep the focus 80% on the fix and prevention, and 0% on blaming anyone.",
        "follow_ups": ["How do you prevent repeat mistakes in a team?"],
    },
    {
        "text": "Describe a major failure in your academics or work and what habit you changed afterward.",
        "category": "conflict-failure",
        "subcategory": "Learning from Failure",
        "interview_round": InterviewRound.BEHAVIORAL,
        "difficulty": DifficultyLevel.EASY,
        "is_star_method": True,
        "keywords": ["honest", "root cause", "new habit", "consistent", "recovery"],
        "fresher": "• Situation: I scored poorly in my second-semester DSA test because I only memorized code before the exam.\n• Task: Fix how I study so I truly understand logic.\n• Action: I started solving 2 small problems daily on paper and writing code from scratch.\n• Result: I cleared the next exam with an A grade and built a steady coding habit.",
        "experienced": "• Situation: Early in my career, I underestimated a third-party API integration and missed a sprint commitment.\n• Task: Deliver cleanly and fix my estimation process.\n• Action: I flagged the delay early, broke remaining tasks into 4-hour chunks, and now always test external APIs on day one.\n• Result: My sprint estimates became far more accurate over the next year.",
        "speaking_guidance": "Pick a real failure—not a fake strength—and highlight the specific habit you changed.",
        "follow_ups": ["How do you estimate unfamiliar tasks now?"],
    },
    {
        "text": "How do you handle a situation where two teammates are arguing and it is slowing down the project?",
        "category": "conflict-failure",
        "subcategory": "Conflict Resolution",
        "interview_round": InterviewRound.BEHAVIORAL,
        "difficulty": DifficultyLevel.MEDIUM,
        "is_star_method": True,
        "keywords": ["neutral", "listen separately", "focus on task", "prototype", "escalate if needed"],
        "fresher": "• Situation: Two friends in my hackathon team argued over the UI layout for over an hour.\n• Task: Help them decide so we could start coding.\n• Action: I asked each to sketch their idea in 5 minutes, and we picked the cleaner one by voting on user ease.\n• Result: Both agreed, tension dropped, and we finished the frontend on time.",
        "experienced": "• Situation: Two engineers disagreed strongly on REST vs GraphQL for an internal dashboard.\n• Task: Resolve the deadlock without hurting team morale.\n• Action: I set up a 20-minute sync focused on timeline and team familiarity rather than personal preference.\n• Result: We picked REST for speed of delivery and documented when GraphQL would make sense later.",
        "speaking_guidance": "Stay neutral, move the discussion from 'who is right' to 'what helps the user/deadline'.",
        "follow_ups": ["When should you escalate a conflict to a manager?"],
    },

    # --- SITUATIONAL & SCENARIO JUDGMENT ---
    {
        "text": "Two critical bugs are reported 10 minutes before a live client release. How do you handle it?",
        "category": "situational-judgment",
        "subcategory": "Release Pressure",
        "interview_round": InterviewRound.HR,
        "difficulty": DifficultyLevel.MEDIUM,
        "is_star_method": False,
        "keywords": ["stay calm", "severity", "inform lead", "rollback option", "communicate"],
        "fresher": "• Check Impact: First, I check what each bug breaks—is it a crash/data loss or just a small UI issue?\n• Inform Lead: I immediately tell my team lead with exact steps to reproduce both bugs.\n• Safe Call: Never push a rushed untested fix—either fix only the blocker with a quick test, or pause the release safely.",
        "experienced": "• Triage Fast: Assess severity, blast radius, and whether a clean rollback or feature-flag disable is possible.\n• Align Stakeholders: Inform the release manager and product owner immediately with clear options (delay 1 hour vs ship with workaround).\n• Verify: Never bypass tests under panic; document both bugs for post-release review.",
        "speaking_guidance": "Show calm triage: assess impact → notify lead → never push untested panic code.",
        "follow_ups": ["What if the client insists on releasing immediately anyway?"],
    },
    {
        "text": "A senior colleague asks you to skip a mandatory quality or security check to meet a deadline. What do you do?",
        "category": "situational-judgment",
        "subcategory": "Workplace Ethics",
        "interview_round": InterviewRound.HR,
        "difficulty": DifficultyLevel.MEDIUM,
        "is_star_method": False,
        "keywords": ["integrity", "explain risk", "polite refusal", "escalate", "safe alternative"],
        "fresher": "• Polite Firmness: I politely explain that skipping a security or quality check can break production or risk user data.\n• Offer Alternative: I suggest running a smaller, focused check on the critical flow so we save time safely.\n• Escalate if Needed: If pressured, I loop in our manager or lead in writing so the decision is transparent.",
        "experienced": "• Stand Ground Respectfully: Explain the concrete production or compliance risk calmly.\n• Propose Safe Scope: Offer to trim non-critical features or run targeted smoke tests rather than bypassing safety/security gates.\n• Audit Trail: Keep approvals documented with the tech lead or manager.",
        "speaking_guidance": "Never say 'yes just this once' and never sound rude—be firm on safety/ethics and offer a practical alternative.",
        "follow_ups": ["Have you ever had to say no to someone senior?"],
    },
    {
        "text": "A client gets upset on a live call because a feature is delayed. How do you respond?",
        "category": "situational-judgment",
        "subcategory": "Client Communication",
        "interview_round": InterviewRound.HR,
        "difficulty": DifficultyLevel.MEDIUM,
        "is_star_method": False,
        "keywords": ["listen calmly", "empathy", "no excuses", "clear date", "follow up"],
        "fresher": "• Listen First: I stay calm, let the client finish speaking without interrupting, and acknowledge their frustration.\n• Be Honest: I explain clearly what caused the delay without making excuses or blaming teammates.\n• Next Step: I share a realistic updated timeline and promise regular status updates until it is done.",
        "experienced": "• De-escalate: Listen actively, validate the business impact of the delay, and avoid defensive excuses.\n• Concrete Plan: Present what is already completed, the exact blocker, and a firm recovery date.\n• Rebuild Trust: Follow up with a short written summary after the call and hit the revised milestone.",
        "speaking_guidance": "Empathy first, facts second, clear recovery date third.",
        "follow_ups": ["What if you cannot give an exact delivery date on the call?"],
    },
    {
        "text": "You notice a teammate is copying client data or proprietary code onto a personal USB drive or public repo. What do you do?",
        "category": "situational-judgment",
        "subcategory": "Data Privacy & Security",
        "interview_round": InterviewRound.HR,
        "difficulty": DifficultyLevel.HARD,
        "is_star_method": False,
        "keywords": ["confidentiality", "NDA", "speak privately", "report to security/lead", "protect client"],
        "fresher": "• Act Immediately: Client data and code are strictly confidential.\n• Clarify & Warn: If it looks like an honest mistake (like pushing to a public GitHub repo), I alert them immediately to remove it and revoke keys.\n• Escalate: Because client trust and security are at stake, I also inform my manager or security team right away.",
        "experienced": "• Protect Client Data: Treat it as a potential security incident under NDA and company policy.\n• Immediate Containment: Speak up immediately if it's an accidental public push so secrets are rotated and history scrubbed, and report to InfoSec/manager per policy.\n• Zero Compromise: Never ignore data-leak risks to protect a friendship.",
        "speaking_guidance": "Be decisive here—security and client confidentiality are non-negotiable.",
        "follow_ups": ["What steps do you take to keep your own code and credentials safe?"],
    },
    {
        "text": "You are assigned to a project using a technology you have never worked with, and the first demo is in 5 days. How do you plan?",
        "category": "situational-judgment",
        "subcategory": "Rapid Upskilling",
        "interview_round": InterviewRound.HR,
        "difficulty": DifficultyLevel.EASY,
        "is_star_method": False,
        "keywords": ["official docs", "core flow first", "timebox", "ask smart questions", "working demo"],
        "fresher": "• Day 1: Read the official quick-start docs to understand the basics and setup.\n• Days 2–3: Build one small working slice of the demo feature first.\n• Days 4–5: Test edge cases, ask my mentor specific questions if stuck over 30 minutes, and rehearse the demo.",
        "experienced": "• Scope & Setup (Day 1): Clarify exact demo requirements and spin up a minimal working skeleton from official docs.\n• Iterative Build (Days 2–3): Focus on the critical end-to-end path and reuse existing team patterns.\n• Hardening (Days 4–5): Add basic tests, get an early peer review, and prepare a clean demo.",
        "speaking_guidance": "Give a day-by-day plan—it proves you don't panic when given unfamiliar tools.",
        "follow_ups": ["How do you decide what to learn deeply vs just enough for the task?"],
    },
]


class Command(BaseCommand):
    help = "Populate Conflict & Failure and Situational & Scenario Judgment categories."

    @transaction.atomic
    def handle(self, *args, **options):
        today = timezone.now().date()
        cat_conflict = Category.objects.get(slug="conflict-failure")
        cat_situational = Category.objects.get(slug="situational-judgment")

        # 1. Re-assign existing failure/conflict questions from behavioral-teamwork into conflict-failure
        moved_conflict = 0
        for q in Question.objects.all():
            low = q.text.lower()
            if any(k in low for k in CONFLICT_FAILURE_KEYWORDS):
                if q.category_id != cat_conflict.id:
                    q.category = cat_conflict
                    q.save(update_fields=["category"])
                    moved_conflict += 1

        # 2. Re-assign existing scenario/critical-thinking "What do you do?" questions (a subset) or keep CDC in situational
        # Let's map scenario questions where text asks "What do you do?" / "How do you react?" / "client" from critical-engineering-judgment -> situational-judgment (split evenly)
        moved_situational = 0
        crit_qs = list(Question.objects.filter(category__slug="critical-engineering-judgment").order_by("id"))
        for idx, q in enumerate(crit_qs):
            if idx % 2 == 0:  # Move half (~24 questions) to Situational & Scenario Judgment so both have ~24+!
                q.category = cat_situational
                q.save(update_fields=["category"])
                moved_situational += 1

        # 3. Seed new dedicated Conflict & Failure + Situational Judgment questions
        companies = list(Company.objects.all())
        roles = list(Role.objects.all())
        created = 0

        for item in NEW_QUESTIONS:
            cat = cat_conflict if item["category"] == "conflict-failure" else cat_situational
            master, was_created = upsert_master_question_with_mapping(
                text=item["text"],
                category=cat,
                subcategory=item["subcategory"],
                interview_round=item["interview_round"],
                difficulty=item["difficulty"],
                question_type=OccurrenceType.INDUSTRY_PRACTICE,
                experience_level="both",
                is_star_method=item["is_star_method"],
                is_featured=True,
                company=None,
                role=None,
            )
            if was_created:
                created += 1

            # Map to all roles & top companies
            for r in roles:
                QuestionMapping.objects.get_or_create(
                    question=master,
                    company=None,
                    role=r,
                    interview_round=item["interview_round"],
                    defaults={"occurrence_type": OccurrenceType.INDUSTRY_PRACTICE, "last_reported_date": today},
                )
            for c in companies[:20]:
                QuestionMapping.objects.get_or_create(
                    question=master,
                    company=c,
                    role=None,
                    interview_round=item["interview_round"],
                    defaults={"occurrence_type": OccurrenceType.INDUSTRY_PRACTICE, "last_reported_date": today},
                )

            kw = item["keywords"]
            profile_map = {
                AnswerProfile.FRESHER: item["fresher"],
                AnswerProfile.EXPERIENCED: item["experienced"],
                AnswerProfile.TECHNICAL: item["experienced"],
                AnswerProfile.SIMPLE: item["fresher"],
                AnswerProfile.PROFESSIONAL: item["experienced"],
                AnswerProfile.INTERNSHIP: item["fresher"],
            }
            for prof, resp in profile_map.items():
                AnswerVersion.objects.update_or_create(
                    question=master,
                    profile=prof,
                    defaults={
                        "sample_response": resp,
                        "key_points": kw[:4],
                        "keywords": kw,
                        "why_it_works": "Clear, calm, and accountable—shows honesty, ownership, and practical problem-solving.",
                        "common_mistakes": ["Blaming teammates or managers", "Giving vague or defensive answers"],
                        "personalization_tips": "Replace the example with one real moment from your college project, lab, or job.",
                        "speaking_guidance": item["speaking_guidance"],
                        "follow_up_questions": item.get("follow_ups", []),
                        "status": ContentStatus.PUBLISHED,
                    },
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Done! Moved {moved_conflict} to Conflict & Failure, {moved_situational} to Situational Judgment, "
                f"and created {created} new questions. Counts -> Conflict & Failure: {Question.objects.filter(category=cat_conflict).count()}, "
                f"Situational & Scenario Judgment: {Question.objects.filter(category=cat_situational).count()}."
            )
        )
