"""
Seed command for Milestone 75 (Questions 49 to 75).
All answers are in SIMPLE, EASY ENGLISH, CRISP, TO THE POINT, with clear BULLET POINTS.
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.taxonomy.models import Role
from apps.content.models import (
    Category,
    Company,
    Question,
    AnswerVersion,
    ContentStatus,
    AnswerProfile,
)


class Command(BaseCommand):
    help = "Seed Questions 49 to 75 in crisp, bullet-pointed simple English to hit 75 questions milestone."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Seeding Milestone 75 questions (49 to 75)..."))

        cats = {c.slug: c for c in Category.objects.all()}
        roles = {r.slug: r for r in Role.objects.all()}
        comps = {c.slug: c for c in Company.objects.all()}

        questions = [
            # -------------------------------------------------------------
            # Q49: WHO IS YOUR ROLE MODEL OR INSPIRATION?
            # -------------------------------------------------------------
            {
                "text": "Who is your role model or inspiration in life, and what specific quality have you adopted from them?",
                "slug": "who-is-your-role-model-and-inspiration",
                "category": "personal-background",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "My role model is Dr. A.P.J. Abdul Kalam, and the biggest lesson I learned from him is humility and perseverance:\n"
                            "• Daily discipline: He came from humble beginnings and worked hard every single day without complaints.\n"
                            "• Handling failure: When the SLV-3 satellite launch failed in 1979, he took full ownership, learned from it, and succeeded the next year.\n"
                            "• How I apply it: When my code breaks or a project fails, I stay calm, take responsibility, and keep debugging until it works."
                        ),
                        "key_points": ["Dr. Kalam's humility and resilience", "Taking ownership of failure (SLV-3)", "Applying calm persistence to debugging"],
                        "why_it_works": "Shows values-driven character. Focuses on actionable character traits rather than superficial fame.",
                        "common_mistakes": ["Naming someone famous just for their wealth", "Saying 'I don't have any role models'"],
                        "personalization_tips": "You can also name a hardworking parent, a school teacher, or an engineer who mentored you.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "My professional inspiration is Satya Nadella for how he transformed Microsoft's engineering culture:\n"
                            "• Learn-it-all vs Know-it-all: He replaced competitive arrogance with curiosity and empathy.\n"
                            "• Cultural empathy: Encouraging teams to collaborate across silos rather than hoard knowledge.\n"
                            "• My takeaway: I bring that mindset into every code review—focusing on mentorship, curiosity, and shared learning."
                        ),
                        "key_points": ["Satya Nadella's 'learn-it-all' mindset", "Cross-team empathy and collaboration", "Applying it to code reviews"],
                        "why_it_works": "Demonstrates leadership maturity and cultural intelligence.",
                        "common_mistakes": ["Listing generic buzzwords without explaining personal application"],
                        "personalization_tips": "Mention a specific leader who influenced your management or coding philosophy.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "Technically, I look up to Linus Torvalds for his uncompromising focus on simplicity and pragmatism:\n"
                            "• Good taste in code: Eliminating special-case edge cases through clean data structures.\n"
                            "• Pragmatic delivery: Building tools that solve real problems (Linux and Git) rather than chasing theoretical fads.\n"
                            "• My practice: I write straightforward, maintainable code rather than clever, unreadable one-liners."
                        ),
                        "key_points": ["Linus Torvalds on clean data structures", "Solving real problems over fads", "Writing maintainable code"],
                        "why_it_works": "Appeals directly to tech leads who value code readability and practical architecture.",
                        "common_mistakes": ["Emulating aggressive communication styles"],
                        "personalization_tips": "Mention how Git or Linux inspired your curiosity.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "My role model is my father, who taught me the value of steady hard work:\n"
                            "• Never giving up: He worked long hours every day to support our family without complaining.\n"
                            "• Honesty: He always kept his promises to clients and neighbors.\n"
                            "• My goal: I bring that same honesty and reliable work ethic to my job every single day."
                        ),
                        "key_points": ["Father as role model", "Steady hard work without complaints", "Honesty and reliability"],
                        "why_it_works": "Grounded, heartfelt, and completely relatable.",
                        "common_mistakes": ["Sounding overly rehearsed"],
                        "personalization_tips": "Share a 5-second genuine memory of what your parent taught you.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "I admire Ratan Tata for his commitment to ethical governance and institutional stewardship:\n"
                            "• Ethics over shortcuts: Prioritizing trust and stakeholder value over short-term gains.\n"
                            "• Long-term vision: Investing in foundational capabilities that endure through market cycles.\n"
                            "• My alignment: I treat organizational commitments and client trust with absolute integrity."
                        ),
                        "key_points": ["Ratan Tata's ethical governance", "Trust over short-term shortcuts", "Institutional stewardship"],
                        "why_it_works": "Exemplifies corporate governance and alignment with long-term trust.",
                        "common_mistakes": ["Focusing only on corporate mergers instead of core values"],
                        "personalization_tips": "Deliver with calm, measured tone.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "My college professor Dr. Sharma inspired me to love software development:\n"
                            "• Patient teaching: He never dismissed silly questions and encouraged hands-on coding.\n"
                            "• Building real things: He pushed us to build live apps instead of just memorizing textbook theory.\n"
                            "• My mindset: As an intern, I approach every task with that same curiosity and hunger to learn."
                        ),
                        "key_points": ["College professor inspiration", "Hands-on coding over textbook memorization", "Curiosity and eagerness to learn"],
                        "why_it_works": "Natural, humble, and shows gratitude for mentorship.",
                        "common_mistakes": ["Pretending you learned everything alone with no guidance"],
                        "personalization_tips": "Mention a professor or lab instructor who encouraged your coding journey.",
                    },
                },
            },

            # -------------------------------------------------------------
            # Q50: STUCK ON A DIFFICULT BUG FOR MORE THAN THREE HOURS
            # -------------------------------------------------------------
            {
                "text": "What do you do when you are stuck on a difficult code bug for more than three hours?",
                "slug": "stuck-on-difficult-bug-more-than-three-hours",
                "category": "technical-problem-solving",
                "role": roles.get("sde-backend"),
                "company": comps.get("zoho"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "I follow the '45-Minute Step-Back Rule' when debugging:\n"
                            "• Step away: After 45 minutes of zero progress, I take a 10-minute walk or grab water to reset my brain.\n"
                            "• Rubber ducking: I explain the logic out loud to myself or write the expected vs actual outputs on paper.\n"
                            "• Ask with context: If I am still stuck, I approach a senior with my findings: 'Here is what I tested, here is the error, and here are the two things that didn't work.'"
                        ),
                        "key_points": ["The 45-minute rule", "Rubber duck debugging on paper", "Asking seniors with tested context, not blank questions"],
                        "why_it_works": "Proves debugging discipline. Shows you don't waste 8 hours staring at a screen, nor do you interrupt seniors without doing your homework.",
                        "common_mistakes": ["Staring at the screen for 8 hours without asking", "Running to a senior developer after 2 minutes"],
                        "personalization_tips": "Mention how writing expected vs actual outputs helped you find a typo or logic flaw.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "For persistent production bugs, I use systematic isolation:\n"
                            "• Binary search the problem: Use git bisect to pinpoint the exact commit that introduced the regression.\n"
                            "• Create a minimal reproducible test case: Strip away third-party dependencies into an isolated unit test.\n"
                            "• Peer pairing: A fresh pair of eyes catches blind spots in 10 minutes that you missed for hours."
                        ),
                        "key_points": ["Git bisect for regression isolation", "Minimal reproducible unit test", "15-minute peer pairing"],
                        "why_it_works": "Shows senior-level diagnostic rigor and collaborative problem solving.",
                        "common_mistakes": ["Randomly modifying code hoping the bug magically disappears"],
                        "personalization_tips": "Mention using git bisect or isolated unit mocks.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "I debug through observability and profiling tools:\n"
                            "• Inspect raw telemetry: Turn on debug logging and check query execution plans via EXPLAIN ANALYZE.\n"
                            "• Memory/Thread profiling: Use tools like Py-Spy, lsof, or strace to detect thread starvation or file descriptor leaks.\n"
                            "• Invariant verification: Place assertions at state boundaries to catch where the invariant breaks."
                        ),
                        "key_points": ["EXPLAIN ANALYZE and debug logging", "Profilers (Py-Spy, strace)", "Boundary assertions"],
                        "why_it_works": "Deep technical troubleshooting—demonstrates you inspect real system state rather than guessing.",
                        "common_mistakes": ["Relying only on print statements"],
                        "personalization_tips": "Mention your preferred profiling or logging tool.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "When code does not work for hours, doing the same thing won't fix it:\n"
                            "• Take a short break: Wash my face or walk for 5 minutes to clear my head.\n"
                            "• Check step by step: Print the data before and after the problem line to see where it changes.\n"
                            "• Ask politely: Ask a teammate for help by showing them what I already tried."
                        ),
                        "key_points": ["Short break to clear mind", "Print data step by step", "Ask teammate politely with what you tried"],
                        "why_it_works": "Simple common sense and clear communication.",
                        "common_mistakes": ["Getting angry and giving up"],
                        "personalization_tips": "Deliver with a calm, friendly tone.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "I treat persistent technical blockers through structured protocol:\n"
                            "• Timeboxed self-investigation: Allocate a strict 60-minute window for root-cause diagnosis.\n"
                            "• Diagnostic documentation: Summarize error signatures, logs, and attempted remediations.\n"
                            "• Collaborative escalation: Engage technical leads before the delay impacts sprint milestones."
                        ),
                        "key_points": ["Timeboxed investigation", "Diagnostic documentation", "Escalation before milestone impact"],
                        "why_it_works": "Exemplifies professional accountability and time management.",
                        "common_mistakes": ["Allowing a blocker to silently consume sprint days"],
                        "personalization_tips": "Mention team standup communication.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "During my college project, I learned not to stay stuck in silence:\n"
                            "• Search official docs: Check official GitHub issues and documentation before random blogs.\n"
                            "• Write down findings: List 3 things I verified so I don't repeat them.\n"
                            "• Ask my mentor: 'I tested X and Y, but Z is failing; could you point me in the right direction?'"
                        ),
                        "key_points": ["Search GitHub issues and docs", "Document what was tested", "Ask mentor for direction, not spoon-feeding"],
                        "why_it_works": "Perfect intern answer: shows initiative, thorough homework, and respect for mentor time.",
                        "common_mistakes": ["Asking 'can you fix my code?'"],
                        "personalization_tips": "Mention reading library documentation.",
                    },
                },
            },

            # -------------------------------------------------------------
            # Q51: TIME YOU WENT ABOVE AND BEYOND ASSIGNED DUTIES
            # -------------------------------------------------------------
            {
                "text": "Tell me about a time you went above and beyond your assigned project duties.",
                "slug": "time-you-went-above-and-beyond",
                "category": "behavioral-teamwork",
                "role": None,
                "company": comps.get("amazon-india"),
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "During our college placement portal project, my only task was building the student profile page:\n"
                            "• Spotted a gap: I noticed seniors spent hours answering the exact same resume formatting questions on WhatsApp.\n"
                            "• Took initiative: Over the weekend, I built a built-in PDF resume validator that checked for missing phone numbers, skills, and links before submission.\n"
                            "• Outcome: Rejected resume errors dropped by 80%, saving our placement cell dozens of hours."
                        ),
                        "situation": "Assigned only the student profile page; noticed placement cell was overwhelmed by formatting errors.",
                        "task": "Help solve the team bottleneck without being asked.",
                        "action": "Built an automated resume validation feature over the weekend.",
                        "result": "Reduced resume rejection errors by 80% and earned praise from faculty.",
                        "key_points": ["Observed a team pain point", "Built automated validator proactively", "80% reduction in resume errors"],
                        "why_it_works": "Shows customer obsession, proactivity, and solving problems without waiting for orders.",
                        "common_mistakes": ["Claiming you did 100% of the project alone while teammates did nothing"],
                        "personalization_tips": "Mention an extra feature or script you built for your team.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "I look for team force-multipliers:\n"
                            "• Developer onboarding bottleneck: New hires took 3 weeks to set up local environments due to undocumented dependencies.\n"
                            "• Built Dockerized setup: Outside sprint hours, I created a one-click Docker Compose environment with seed test data.\n"
                            "• Business impact: Onboarding time dropped from 15 days to under 2 hours, saving hundreds of engineering hours."
                        ),
                        "key_points": ["Developer onboarding bottleneck", "One-click Docker Compose environment", "Onboarding cut from 15 days to 2 hours"],
                        "why_it_works": "Senior engineers create leverage. Improving team developer experience (DX) shows true engineering leadership.",
                        "common_mistakes": ["Bragging about working 90 hours a week (burnout is not a badge of honor)"],
                        "personalization_tips": "Mention automating CI/CD or local Docker setups.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "I automated our manual database migration verification:\n"
                            "• Risk identified: Teammates manually verified schema migrations, occasionally missing foreign key locks.\n"
                            "• Custom linter: I wrote a pre-commit Python script that parsed SQL migration files and flagged unindexed foreign keys.\n"
                            "• Result: Caught 12 missing indexes in CI before they reached staging, preventing query slowdowns."
                        ),
                        "key_points": ["Identified schema migration risks", "Pre-commit SQL linter script", "Caught 12 missing indexes before production"],
                        "why_it_works": "Shows technical craftsmanship and building automated guardrails.",
                        "common_mistakes": ["Building overly complex tools that nobody uses"],
                        "personalization_tips": "Mention writing pre-commit hooks or GitHub Actions.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "I always try to help my team beyond my basic tasks:\n"
                            "• Finished my work early: After finishing my webpage, I noticed my teammate was sick with fever.\n"
                            "• Stepped in to help: I took over their testing work and documented all the test cases.\n"
                            "• Result: Our team submitted the project on time, and our friend recovered without stress."
                        ),
                        "key_points": ["Finished own work first", "Helped sick teammate", "Submitted project on time"],
                        "why_it_works": "Shows genuine kindness, empathy, and team loyalty.",
                        "common_mistakes": ["Sounding boastful"],
                        "personalization_tips": "Share a real story of supporting a friend during a project.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "I focus on institutional enablement:\n"
                            "• Knowledge gap: Our client delivery lacked standardized user documentation.\n"
                            "• Authored runbook: Created an end-to-end operational runbook with visual troubleshooting flowcharts.\n"
                            "• Outcome: Client support tickets decreased by 35% in the following quarter."
                        ),
                        "key_points": ["Knowledge enablement", "Operational runbook with flowcharts", "35% drop in client support tickets"],
                        "why_it_works": "Shows client-centric ownership and structured operational improvement.",
                        "common_mistakes": ["Focusing on personal glory rather than client outcomes"],
                        "personalization_tips": "Mention creating SOPs or client runbooks.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "During my internship, I organized our team's fragmented documentation:\n"
                            "• Messy Wiki: Team documentation was scattered across three different tools.\n"
                            "• Consolidated Wiki: Stayed late for two days to organize all setup guides into a single clean Notion workspace.\n"
                            "• Team reaction: The engineering lead pinned my guide and used it for all future intern batches."
                        ),
                        "key_points": ["Noticed fragmented documentation", "Consolidated into a clean single workspace", "Adopted by lead for future batches"],
                        "why_it_works": "Shows great initiative—cleaning up documentation is immensely appreciated by senior teams.",
                        "common_mistakes": ["Claiming you redesigned the company's whole architecture as an intern"],
                        "personalization_tips": "Mention updating README files or documentation wikis.",
                    },
                },
            },

            # -------------------------------------------------------------
            # Q52: HANDLING REPETITIVE, BORING, OR MONOTONOUS WORK
            # -------------------------------------------------------------
            {
                "text": "How do you stay motivated when assigned repetitive, boring, or monotonous work?",
                "slug": "handling-repetitive-boring-monotonous-work",
                "category": "work-ethic-relocation",
                "role": None,
                "company": comps.get("tcs"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "I treat repetitive tasks as an opportunity to automate and build precision:\n"
                            "• Find meaning: Foundational tasks like testing or data entry teach you how the system actually works from the bottom up.\n"
                            "• Automate: If I have to do the same task 10 times, I write a quick Python script or Excel formula to speed it up.\n"
                            "• Pride in quality: I make sure my accuracy is 100% so my seniors know I am completely dependable."
                        ),
                        "key_points": ["Learn system mechanics from bottom up", "Automate repetitive steps with Python scripts", "100% accuracy and dependability"],
                        "why_it_works": "IT service firms (TCS, Infosys, Wipro) have maintenance and support projects. Showing that you don't complain and instead automate tasks makes you an ideal hire.",
                        "common_mistakes": ["Saying 'I hate boring work and will refuse to do it'", "Admitting you get careless when bored"],
                        "personalization_tips": "Mention a small Python script or Excel macro you wrote to clean data.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "In production engineering, repetitive work is technical debt waiting for automation:\n"
                            "• Automate toil: I apply Google SRE principles—identify operational toil and eliminate it using CI/CD or scripts.\n"
                            "• Gamify accuracy: Focus on zero defect rates while designing the long-term automated solution.\n"
                            "• Empower teammates: Share the automation script so the entire sprint team reclaims hours."
                        ),
                        "key_points": ["SRE principle: eliminate operational toil", "Zero defect execution", "Share scripts across the team"],
                        "why_it_works": "Demonstrates engineering maturity: turning boring manual chores into automated software assets.",
                        "common_mistakes": ["Complaining about lack of 'glamorous' work"],
                        "personalization_tips": "Mention Bash, Python, or Ansible automation.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "I turn repetitive workflows into automated software pipelines:\n"
                            "• Identify patterns: Analyze recurring manual steps (e.g., test data seeding or log extraction).\n"
                            "• Write CLI utilities: Build small CLI scripts or cron jobs using Python/Go.\n"
                            "• Document and version: Commit scripts to the team repo so the task never needs to be done manually again."
                        ),
                        "key_points": ["Pattern identification", "Custom CLI utilities / cron jobs", "Commit automation to team repo"],
                        "why_it_works": "Software engineering at its best: writing code so humans don't have to be robots.",
                        "common_mistakes": ["Spending 40 hours automating a 5-minute one-off task"],
                        "personalization_tips": "Mention a CLI tool or script you authored.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "Every job has some repetitive work, and I take it seriously:\n"
                            "• Stay focused: I listen to music or take short breaks so I don't lose concentration.\n"
                            "• Check for zero mistakes: Even if it is simple work, I make sure there are no errors.\n"
                            "• Find faster ways: I try to find keyboard shortcuts or simple tools to do it faster."
                        ),
                        "key_points": ["Every job has repetitive work", "Zero mistakes through focus", "Using shortcuts to speed up"],
                        "why_it_works": "Humble, reliable, and shows you can be trusted with foundational work.",
                        "common_mistakes": ["Saying you get bored easily"],
                        "personalization_tips": "Deliver with an honest, patient smile.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "Operational consistency is foundational to organizational excellence:\n"
                            "• Professional discipline: Consistent execution of routine tasks maintains service SLAs and client trust.\n"
                            "• Process optimization: Document inefficiencies to propose standard operating procedure (SOP) enhancements.\n"
                            "• Strategic perspective: Reliable execution at the baseline level establishes credibility for higher-tier responsibilities."
                        ),
                        "key_points": ["Operational discipline maintains SLAs", "Propose SOP enhancements", "Credibility for higher responsibilities"],
                        "why_it_works": "Shows executive perspective and corporate maturity.",
                        "common_mistakes": ["Looking down on routine tasks"],
                        "personalization_tips": "Mention SLA compliance and process documentation.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "As an intern, routine tasks are how I proved my reliability:\n"
                            "• Learning the details: Writing manual test cases taught me every screen and button in our app.\n"
                            "• Speed benchmark: I timed myself to see if I could finish faster each day with 100% accuracy.\n"
                            "• Earned trust: Because I did the routine work with zero errors, my mentor assigned me core backend features next."
                        ),
                        "key_points": ["Learned app details through manual tests", "Timed myself for speed and accuracy", "Earned trust to get core backend tasks"],
                        "why_it_works": "Every manager loves this answer: interns who prove themselves on small tasks earn the right to work on big features.",
                        "common_mistakes": ["Demanding to design complex systems on day one"],
                        "personalization_tips": "Mention manual testing or writing API docs as an intern.",
                    },
                },
            },

            # -------------------------------------------------------------
            # PUZZLE 6: 3 BOXES WITH INCORRECT FRUIT LABELS
            # -------------------------------------------------------------
            {
                "text": "Puzzle: You have 3 closed boxes labeled 'Apples', 'Oranges', and 'Apples & Oranges'. You are told that EVERY box is incorrectly labeled. You can pick and inspect exactly ONE fruit from ONE box without looking inside. How do you correctly label all three boxes?",
                "slug": "puzzle-3-boxes-incorrect-fruit-labels",
                "category": "puzzles-analytical-riddles",
                "role": None,
                "company": comps.get("infosys"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "The trick is to pick ONE fruit from the box labeled 'Apples & Oranges':\n"
                            "• Why this box? Since ALL labels are wrong, the box labeled 'Apples & Oranges' CANNOT be mixed—it MUST be either ALL Apples or ALL Oranges!\n"
                            "• Case 1: You pull an Apple. That box is definitely 'ALL Apples'. Now look at the box labeled 'Oranges'. Since its label is wrong, it cannot be Oranges, and Apples is already taken—so it MUST be 'Apples & Oranges'! The last box labeled 'Apples' must be 'ALL Oranges'.\n"
                            "• Case 2: You pull an Orange. That box is 'ALL Oranges'. The box labeled 'Apples' must be 'Apples & Oranges', and the box labeled 'Oranges' must be 'ALL Apples'.\n"
                            "• Outcome: With just 1 pick from the mixed box, all three boxes are solved!"
                        ),
                        "key_points": ["Crucial first step: Pick from the box labeled 'Apples & Oranges'", "Since all labels are wrong, that box is purely single-fruit", "Deduce remaining two boxes by elimination"],
                        "why_it_works": "Classic campus placement puzzle. Explaining the logical constraint (all labels are wrong) shows fast deductive reasoning.",
                        "common_mistakes": ["Picking from 'Apples' or 'Oranges' (fails because picking an apple from 'Apples' gives zero new information)", "Forgetting that ALL labels are guaranteed wrong"],
                        "personalization_tips": "Use small hand motions to point to the boxes as you explain.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "We solve this using constraint satisfaction and derangement elimination:\n"
                            "• Constraint: The labeling permutation has zero fixed points (derangement of size 3).\n"
                            "• Maximize information entropy: The state labeled {A, O} has candidate set {A} or {O} (never {A, O}). A single sample collapses its state space with probability 1.\n"
                            "• Cascading deduction: Once the {A, O} label is assigned its true singleton identity, the remaining two labels have only one valid non-matching assignment.\n"
                            "• Result: Exactly 1 sample resolves the derangement."
                        ),
                        "key_points": ["Derangement constraint (zero fixed points)", "Information entropy maximization via the mixed box", "Cascading deduction resolves all labels"],
                        "why_it_works": "Demonstrates mathematical rigor and information theory classification.",
                        "common_mistakes": ["Failing to state why sampling singleton boxes yields ambiguous state branches"],
                        "personalization_tips": "Relate to constraint satisfaction problems in AI.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "From an algorithmic standpoint, this is state space pruning on a 3-element permutation:\n"
                            "• Possible true states given false labels: If Label = Mixed, True State ∈ {All_Apples, All_Oranges}.\n"
                            "• Sampling Box('Mixed') returns token T ∈ {Apple, Orange}. If T = Apple, Box('Mixed') := All_Apples.\n"
                            "• By bijective mapping and the false label constraint: Box('Oranges') cannot be Oranges, so Box('Oranges') := Mixed. Box('Apples') := All_Oranges.\n"
                            "• Query complexity: Exactly 1 read query."
                        ),
                        "key_points": ["State space pruning", "Single query resolution on Box('Mixed')", "Query complexity = 1"],
                        "why_it_works": "Crisp mapping to data structures and bijection constraints.",
                        "common_mistakes": ["Over-complicating without naming the fruit chosen"],
                        "personalization_tips": "Mention query complexity in database lookups.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "Here is the easy solution:\n"
                            "• Pick from the box labeled 'Apples & Oranges'.\n"
                            "• Because every label is wrong, this box cannot have both fruits—it only has one fruit inside!\n"
                            "• If you pull out an Apple, that box is Apples. The box labeled 'Oranges' must be the mixed one. The box labeled 'Apples' must be Oranges.\n"
                            "• Just picking 1 fruit from the mixed box solves everything!"
                        ),
                        "key_points": ["Pick from mixed box only", "All labels are guaranteed wrong", "One pull solves all three"],
                        "why_it_works": "Clear, friendly, and easy to follow.",
                        "common_mistakes": ["Picking from the wrong box"],
                        "personalization_tips": "Deliver with an easy smile.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "The solution leverages constraint boundaries to minimize inspection cycles:\n"
                            "• Constraint analysis: The system operating under a 100% error rate ensures the composite label represents a pure inventory.\n"
                            "• Targeted sampling: Sampling the composite node provides definitive ground truth for that cohort.\n"
                            "• Deterministic reconciliation: The remaining two entities are reconciled by exclusion. Total audits required: 1."
                        ),
                        "key_points": ["Constraint boundary analysis", "Targeted composite node sampling", "Deterministic reconciliation by exclusion"],
                        "why_it_works": "Concise, professional, and structured.",
                        "common_mistakes": ["Using heavy vocabulary without stating the correct answer"],
                        "personalization_tips": "Keep your tone confident and steady.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "I loved this puzzle during our campus placement prep:\n"
                            "• Common trap: People usually pick from the Apples or Oranges box, which leaves ambiguity.\n"
                            "• Breakthrough: You MUST pick from the 'Apples & Oranges' box because you know for a fact it isn't mixed!\n"
                            "• Result: Whatever fruit you pull out immediately identifies that box and unlocks the other two by simple elimination."
                        ),
                        "key_points": ["Highlights the common trap", "Breakthrough: mixed box has 100% certainty of being single-fruit", "Simple elimination unlocks all three"],
                        "why_it_works": "Shows natural analytical thinking and clear communication.",
                        "common_mistakes": ["Saying you need 2 picks"],
                        "personalization_tips": "Mention your campus aptitude practice sessions.",
                    },
                },
            },

            # -------------------------------------------------------------
            # CRITICAL TECH 6: SYNCHRONOUS VS ASYNCHRONOUS PROGRAMMING
            # -------------------------------------------------------------
            {
                "text": "How do you explain the difference between Synchronous and Asynchronous programming to a non-technical person using a real-world analogy?",
                "slug": "synchronous-vs-asynchronous-programming-analogy",
                "category": "critical-engineering-judgment",
                "role": roles.get("full-stack-engineer"),
                "company": comps.get("swiggy"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "I explain it using the 'Coffee Shop vs Restaurant' analogy:\n"
                            "• Synchronous (Waiting in line at a bank counter): You stand at the counter. The clerk works on your deposit. You cannot leave, read a book, or buy coffee until the clerk hands you your receipt. Everything is blocked in line.\n"
                            "• Asynchronous (Ordering at McDonald's / Starbucks): You place your order, pay, and the cashier hands you a token or buzzer with a number. You don't freeze at the counter—you walk away, sit with your friends, or browse your phone. When the coffee is ready, the buzzer rings (the callback/promise), and you pick it up!\n"
                            "• In code: Asynchronous code lets your website keep responding to clicks while waiting for the database to fetch data."
                        ),
                        "key_points": ["Sync: Standing at the bank counter (blocked waiting)", "Async: Food order buzzer/token (free to do other things until callback)", "In code: Keeps UI responsive during slow database queries"],
                        "why_it_works": "The restaurant buzzer analogy makes callbacks, promises, and non-blocking I/O instantly intuitive to anyone.",
                        "common_mistakes": ["Using words like 'event loop' or 'single-threaded' before establishing the analogy", "Confusing asynchronous programming with multi-threading"],
                        "personalization_tips": "Mention the Swiggy delivery notification analogy (you place an order and go back to work; notification pings when food arrives).",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "At an architectural level, the distinction is thread blocking versus non-blocking event loops:\n"
                            "• Synchronous (Blocking I/O): A thread initiates a network I/O request and enters a sleep/wait state, holding CPU stack memory and thread pool capacity idle for 200ms.\n"
                            "• Asynchronous (Non-Blocking I/O): The thread registers a callback/future with the OS kernel (via epoll on Linux or kqueue on BSD) and immediately returns to the pool to process incoming HTTP requests.\n"
                            "• Impact: A sync server needs 1,000 threads to handle 1,000 concurrent requests; an async server (Node.js/FastAPI) handles 10,000+ connections on a single thread with minimal memory."
                        ),
                        "key_points": ["Thread blocking vs non-blocking I/O", "Kernel event demultiplexing (epoll/kqueue)", "Resource scaling: 1,000 threads vs 1 single thread handling 10,000 connections"],
                        "why_it_works": "Demonstrates systems engineering mastery and why async architecture powers modern high-throughput backends.",
                        "common_mistakes": ["Claiming async code executes CPU-intensive calculations faster"],
                        "personalization_tips": "Mention experience with FastAPI, Node.js event loops, or Go goroutines.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "Technically, asynchronous code decouples request initiation from execution completion:\n"
                            "• Call stack vs Event Queue: In sync code, execution runs linearly down the call stack. In async code, I/O operations are offloaded to OS background workers.\n"
                            "• Event Loop: When the I/O completes, the callback/promise resolution is pushed onto the Task/Microtask Queue, and the Event Loop pushes it back onto the call stack once empty.\n"
                            "• Trade-off: High I/O concurrency at the cost of stack trace complexity and race condition risks."
                        ),
                        "key_points": ["Decoupling initiation from completion", "Call stack, Task Queue, and Event Loop mechanics", "High I/O concurrency vs stack trace debugging complexity"],
                        "why_it_works": "Precise computer science breakdown of the JavaScript/Python event loop.",
                        "common_mistakes": ["Confusing microtask queues with macrotask queues"],
                        "personalization_tips": "Mention Promise.all or async/await concurrency.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "Here is the simplest way to picture it:\n"
                            "• Synchronous is like a phone call: You speak, they reply. Neither can do anything else until the call ends.\n"
                            "• Asynchronous is like a WhatsApp message: You send a message, put your phone in your pocket, and cook dinner. When they reply, your phone dings, and you read it.\n"
                            "• In computer apps: Async lets the app stay smooth and fast while it waits for pictures or data to load."
                        ),
                        "key_points": ["Phone call analogy for Synchronous", "WhatsApp message analogy for Asynchronous", "Keeps computer apps smooth without freezing"],
                        "why_it_works": "Everyone uses WhatsApp and phone calls—instantly understandable and memorable.",
                        "common_mistakes": ["Using tech jargon in a simple response"],
                        "personalization_tips": "Deliver with an easy, conversational cadence.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "The distinction drives system scalability and user experience:\n"
                            "• Synchronous processing mandates sequential dependency, ensuring immediate consistency at the cost of latency and throughput bottlenecks.\n"
                            "• Asynchronous architectures decouple high-latency dependencies (e.g., payment confirmations, automated emails), maximizing responsiveness and system resilience.\n"
                            "• Business impact: Transitioning customer-facing systems to asynchronous processing ensures platforms remain responsive during high-volume flash sales."
                        ),
                        "key_points": ["Sequential dependency vs decoupled resilience", "Maximizing responsiveness during traffic surges", "Business impact on platform availability"],
                        "why_it_works": "Connects software design directly to business revenue and scalability.",
                        "common_mistakes": ["Overlooking the operational cost of managing async message queues"],
                        "personalization_tips": "Mention handling payment callbacks or order confirmation emails.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "When I built my first web app, clicking 'Submit' froze the whole screen for three seconds because my code was synchronous. My mentor explained it using the restaurant buzzer analogy: instead of freezing at the counter, get a buzzer and let the customer sit down. Switching my API calls to async/await was magical—the page stayed completely smooth while loading data in the background. It taught me that good software should never freeze the user's screen."
                        ),
                        "key_points": ["Personal story of frozen screen", "Restaurant buzzer analogy", "Good software never freezes the user screen"],
                        "why_it_works": "Shows natural learning, humble self-correction, and customer-focused engineering.",
                        "common_mistakes": ["Pretending you never wrote blocking code"],
                        "personalization_tips": "Mention your first React fetch or Python request experience.",
                    },
                },
            },
        ]

        total_q = 0
        total_a = 0

        for q_data in questions:
            cat = cats[q_data["category"]]
            role = q_data.get("role")
            comp = q_data.get("company")

            question, _ = Question.objects.update_or_create(
                slug=q_data["slug"],
                defaults={
                    "text": q_data["text"],
                    "category": cat,
                    "role": role,
                    "company": comp,
                    "is_star_method": q_data.get("is_star_method", False),
                    "is_featured": q_data.get("is_featured", False),
                    "status": ContentStatus.PUBLISHED,
                },
            )
            total_q += 1

            for profile, ans_data in q_data["answers"].items():
                AnswerVersion.objects.update_or_create(
                    question=question,
                    profile=profile,
                    defaults={
                        "sample_response": ans_data["sample_response"],
                        "key_points": ans_data.get("key_points", []),
                        "why_it_works": ans_data.get("why_it_works", ""),
                        "common_mistakes": ans_data.get("common_mistakes", []),
                        "personalization_tips": ans_data.get("personalization_tips", ""),
                        "situation": ans_data.get("situation", ""),
                        "task": ans_data.get("task", ""),
                        "action": ans_data.get("action", ""),
                        "result": ans_data.get("result", ""),
                        "status": ContentStatus.PUBLISHED,
                    },
                )
                total_a += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded {total_q} questions with {total_a} crisp, bullet-pointed answers!"
            )
        )
