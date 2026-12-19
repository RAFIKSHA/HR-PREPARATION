"""
Seed Finance, Consulting, Product Management, HR, Sales & Marketing, and R&D questions,
and ensure every single one of the 24 departments/roles has 100+ relevant mapped questions.
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from apps.taxonomy.models import Role
from apps.content.models import (
    DifficultyLevel,
    InterviewRound,
    Question,
    QuestionMapping,
    OccurrenceType,
)
from apps.content.dept_seeder import seed_department_batch

FIN_COS = ["goldman-sachs", "jpmorgan-chase", "morgan-stanley", "deloitte", "zerodha", "stripe", "razorpay"]
CON_COS = ["mckinsey", "bcg", "bain", "deloitte", "accenture", "capgemini", "cognizant"]
PM_COS = ["google", "amazon", "microsoft", "atlassian", "flipkart", "swiggy", "razorpay", "phonepe"]
HR_COS = ["tcs", "infosys", "wipro", "hcltech", "accenture", "amazon", "deloitte"]

ITEMS = [
    # Finance
    ("What is Discounted Cash Flow (DCF) valuation in simple words?", "technical-problem-solving", "Finance & Valuation", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["future cash flows", "discount rate WACC", "present value"],
     "• Core Idea: A business is worth the sum of all future cash it will generate, discounted back to today's rupee value.\n• Steps: Forecast 5-year Free Cash Flows, add a Terminal Value, and discount using WACC (risk/cost of capital).",
     "• Key Insight: Money today is worth more than money in 5 years because of inflation and risk.",
     FIN_COS, ["finance", "consulting"]),

    ("What is the difference between Debt and Equity financing, and which is cheaper?", "technical-problem-solving", "Corporate Finance", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["interest tax shield", "fixed obligation", "ownership dilution"],
     "• Debt (Loans/Bonds): Cheaper because lenders take lower risk and interest is tax-deductible, but missing payments risks bankruptcy.\n• Equity (Shares): No fixed repayment, but dilutes ownership and costs more because shareholders expect higher returns.",
     "• Balance: Companies use a mix (WACC) that balances tax savings against bankruptcy risk.",
     FIN_COS, ["finance", "consulting"]),

    ("What is EBITDA and why do investors look at it?", "technical-problem-solving", "Finance & Accounting", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["operating cash proxy", "before interest/tax/depreciation", "compare companies"],
     "• Meaning: Earnings Before Interest, Taxes, Depreciation, and Amortization.\n• Why Used: Strips out financing choices, tax rates, and non-cash accounting so you can compare the core operating profitability of two companies fairly.",
     "• Caveat: EBITDA ignores real CapEx spending—never confuse it with true Free Cash Flow.",
     FIN_COS, ["finance", "consulting", "business-analyst-apm"]),

    ("What is ROE vs ROI and how do you break down ROE (DuPont)?", "technical-problem-solving", "Financial Analysis", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["Net Income / Equity", "Profit Margin × Asset Turnover × Leverage"],
     "• ROI: Return on a specific project/investment.\n• ROE: Return earned on shareholders' equity (Net Income / Equity).\n• DuPont Insight: Breaks ROE into Profitability × Efficiency × Leverage—showing whether high ROE came from great margins or risky debt.",
     "• Red Flag: Always check if high ROE is driven by heavy debt!",
     FIN_COS, ["finance", "business-analyst-apm"]),

    # Consulting & Product Management
    ("What is the MECE framework in Consulting?", "technical-problem-solving", "Consulting", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["Mutually Exclusive", "Collectively Exhaustive", "zero overlap or gaps"],
     "• Meaning: Breaking a big problem into clean buckets that do NOT overlap (Mutually Exclusive) and cover EVERY possibility (Collectively Exhaustive).\n• Example: Splitting profit drop into Revenue vs Cost, or splitting users into New vs Returning.",
     "• Value: Stops messy brainstorming and keeps client recommendations crystal clear.",
     CON_COS, ["consulting", "product-manager", "business-analyst-apm"]),

    ("A company's profits dropped 20% this year. How do you structure the diagnosis?", "technical-problem-solving", "Consulting Case", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["Profit = Revenue - Cost", "Price × Volume", "Fixed vs Variable"],
     "• Tree: Profit = (Price × Volume) - (Fixed Costs + Variable Costs).\n• Isolate Side: First check if Revenue fell or Costs rose.\n• Drill Down: If Volume fell, check which region/product/segment dropped; if Costs rose, check raw materials, logistics, or discounts.",
     "• Golden Rule: State your 2-branch tree upfront before asking for numbers.",
     CON_COS, ["consulting", "business-analyst-apm", "finance", "product-manager"]),

    ("What is a North Star Metric and give examples for Spotify and Swiggy?", "technical-problem-solving", "Product Management", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["value delivered to user", "sustainable growth", "weekly orders/listening time"],
     "• Definition: The single metric that best captures core value delivered to users AND drives long-term revenue.\n• Examples: For Spotify, 'Time spent listening'; for Swiggy, 'Completed weekly orders delivered on time'.",
     "• Warning: Pair every North Star with a guardrail metric (like crash rate or refund rate) so teams don't game it.",
     PM_COS, ["product-manager", "data-analyst", "business-analyst-apm"]),

    ("How do you decide whether to build a feature in-house vs buy a third-party SaaS tool?", "technical-problem-solving", "Product & Strategy", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["core differentiator", "time to market", "maintenance cost"],
     "• Build In-House: Only if it is your core competitive advantage (like Swiggy's dispatch algorithm).\n• Buy / Integrate: For standard plumbing like payments (Stripe/Razorpay), auth, or email—saves months of engineering and maintenance.",
     "• Rule: Spend engineering hours on what makes customers choose YOU.",
     PM_COS + ["zoho", "freshworks"], ["product-manager", "project-manager", "sde-backend", "consulting"]),

    # HR, Sales & Marketing
    ("How do you run a structured, bias-free interview as an HR interviewer?", "technical-problem-solving", "Human Resources", InterviewRound.HR, DifficultyLevel.EASY,
     ["standard rubric", "role-based questions", "behavioral evidence", "scorecard"],
     "• Same Baseline: Ask every candidate the same core role questions scored against a clear 1–5 rubric.\n• Evidence Over Gut Feel: Probe for real past examples (STAR) instead of judging confidence or college brand alone.\n• Notes: Write factual notes immediately before discussing with the panel.",
     "• Benefit: Fairer hiring and far better retention.",
     HR_COS, ["hr-talent"]),

    ("What is Employee Attrition and how can HR reduce early 6-month dropouts?", "technical-problem-solving", "Human Resources", InterviewRound.HR, DifficultyLevel.MEDIUM,
     ["onboarding buddy", "clear 30-60-90 expectations", "stay interviews"],
     "• Early Attrition Cause: Usually mismatched role expectations, confusing onboarding, or feeling isolated.\n• Fixes: Set clear 30-60-90 day milestones, pair every new joiner with a buddy, and run 45-day check-in 'stay interviews' to fix issues before they quit.",
     "• Metric: Track 90-day retention and onboarding satisfaction.",
     HR_COS, ["hr-talent", "operations-manager"]),

    ("What is the Marketing Funnel (TOFU, MOFU, BOFU) and one metric for each?", "technical-problem-solving", "Sales & Marketing", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["Awareness", "Consideration", "Conversion", "CTR & Conversion Rate"],
     "• TOFU (Awareness): Reaching new people via SEO, content, or ads (Metric: Impressions / Traffic).\n• MOFU (Consideration): Building trust via demos, webinars, or case studies (Metric: Signups / Lead quality).\n• BOFU (Conversion): Turning leads into paying customers (Metric: Trial-to-Paid %).",
     "• Focus: Fix leaks at the bottom of the funnel before pouring more ad spend at the top.",
     ["salesforce", "zoho", "freshworks", "adobe", "google"], ["sales-and-marketing", "product-manager"]),

    ("How do you handle a customer asking for a heavy discount during a B2B sales call?", "technical-problem-solving", "Sales & Negotiation", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["value before price", "trade-off (annual plan)", "never discount free"],
     "• Pause & Anchor Value: Never drop price immediately—ask what budget constraint they have and remind them of the ROI/time saved.\n• Give-Get Trade-Off: If offering a 10% discount, ask for something back—like an annual upfront contract, multi-year commit, or case-study testimonial.",
     "• Rule: Discounting without a trade-off trains buyers to always push lower.",
     ["salesforce", "zoho", "freshworks", "oracle"], ["sales-and-marketing", "consulting"]),
]


class Command(BaseCommand):
    help = "Seed Finance, Consulting, PM, HR & Sales questions and guarantee 100+ mapped questions per department."

    @transaction.atomic
    def handle(self, *args, **options):
        created = seed_department_batch(ITEMS)
        today = timezone.now().date()

        # Ensure every single one of the 24 roles has all Common HR, Behavioral, Conflict,
        # Situational, Aptitude, and Puzzle questions mapped (so every department has 100+!)
        roles = list(Role.objects.all())
        broad_rounds = {
            InterviewRound.HR,
            InterviewRound.BEHAVIORAL,
            InterviewRound.APTITUDE,
            InterviewRound.PUZZLE,
        }
        broad_qs = list(Question.objects.filter(interview_round__in=broad_rounds))
        company_specific_words = ["tcs", "infosys", "wipro", "hcltech", "cognizant", "accenture", "capgemini", "tech mahindra", "genc", "nqt", "c-life", "ninja", "tata group", "spirit of wipro", "mysuru"]

        new_maps = 0
        for q in broad_qs:
            q_low = q.text.lower()
            if any(w in q_low for w in company_specific_words):
                continue
            for r in roles:
                _, was_created = QuestionMapping.objects.get_or_create(
                    question=q,
                    company=None,
                    role=r,
                    interview_round=q.interview_round,
                    defaults={
                        "occurrence_type": OccurrenceType.INDUSTRY_PRACTICE,
                        "last_reported_date": today,
                    },
                )
                if was_created:
                    new_maps += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Biz/Fin/HR batch done: {created} new questions, {new_maps} role mappings. Total Master Questions: {Question.objects.count()}"
            )
        )
