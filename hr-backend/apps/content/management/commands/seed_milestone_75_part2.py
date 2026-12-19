"""
Seed command for Milestone 75 Part 2 (Questions 55 to 75).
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
    help = "Seed Questions 55 to 75 in crisp, bullet-pointed simple English to complete Milestone 75."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Seeding Milestone 75 Part 2 (Questions 55 to 75)..."))

        cats = {c.slug: c for c in Category.objects.all()}
        roles = {r.slug: r for r in Role.objects.all()}
        comps = {c.slug: c for c in Company.objects.all()}

        # Helper to build consistent 6 profiles in crisp bullet points
        def make_crisp_answers(fresher_b, exp_b, tech_b, simple_b, prof_b, intern_b, key_pts, why_works, mistakes, tip, star=None):
            ans = {
                AnswerProfile.FRESHER: {
                    "sample_response": fresher_b,
                    "key_points": key_pts,
                    "why_it_works": why_works,
                    "common_mistakes": mistakes,
                    "personalization_tips": tip,
                },
                AnswerProfile.EXPERIENCED: {
                    "sample_response": exp_b,
                    "key_points": key_pts,
                    "why_it_works": why_works,
                    "common_mistakes": mistakes,
                    "personalization_tips": tip,
                },
                AnswerProfile.TECHNICAL: {
                    "sample_response": tech_b,
                    "key_points": key_pts,
                    "why_it_works": why_works,
                    "common_mistakes": mistakes,
                    "personalization_tips": tip,
                },
                AnswerProfile.SIMPLE: {
                    "sample_response": simple_b,
                    "key_points": key_pts,
                    "why_it_works": why_works,
                    "common_mistakes": mistakes,
                    "personalization_tips": tip,
                },
                AnswerProfile.PROFESSIONAL: {
                    "sample_response": prof_b,
                    "key_points": key_pts,
                    "why_it_works": why_works,
                    "common_mistakes": mistakes,
                    "personalization_tips": tip,
                },
                AnswerProfile.INTERNSHIP: {
                    "sample_response": intern_b,
                    "key_points": key_pts,
                    "why_it_works": why_works,
                    "common_mistakes": mistakes,
                    "personalization_tips": tip,
                },
            }
            if star:
                for p in ans.values():
                    p["situation"] = star["s"]
                    p["task"] = star["t"]
                    p["action"] = star["a"]
                    p["result"] = star["r"]
            return ans

        questions_data = [
            # -------------------------------------------------------------
            # Q55: WHY DID YOU CHOOSE YOUR COLLEGE BRANCH?
            # -------------------------------------------------------------
            {
                "text": "Why did you choose your specific engineering branch or degree in college?",
                "slug": "why-did-you-choose-your-college-branch",
                "category": "personal-background",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I chose Computer Science because I love seeing immediate results from logic:\n"
                        "• Building from scratch: Writing 20 lines of code and seeing an interactive website run on screen felt empowering.\n"
                        "• Problem-solving focus: Coursework in Data Structures and Algorithms trained my brain to break complex problems into smaller steps.\n"
                        "• Looking forward: I want to apply these foundations to build scalable software for real customers."
                    ),
                    exp_b=(
                        "My academic choice was guided by a desire to master scalable computing systems:\n"
                        "• Theoretical grounding: Operating systems and network theory provided the mental models I use daily in backend architecture.\n"
                        "• Algorithmic discipline: Understanding time and space complexity helped me optimize production query performance.\n"
                        "• Career trajectory: It established a durable foundation that enables me to adapt across cloud and distributed technologies."
                    ),
                    tech_b=(
                        "I was fascinated by how abstraction layers turn silicon into software:\n"
                        "• Systems curiosity: Learning how compilers translate high-level code to assembly and machine instructions.\n"
                        "• Networking foundations: Understanding TCP/IP packet transmission and memory architectures.\n"
                        "• Practical impact: It gave me first-principles debugging instincts that frameworks alone cannot teach."
                    ),
                    simple_b=(
                        "I chose this branch because I really enjoy building things on computers:\n"
                        "• Creating things: It felt amazing to type code and see a real website work.\n"
                        "• Solving puzzles: I enjoy solving logic problems step by step.\n"
                        "• Clear goal: I knew I wanted to build my career writing software."
                    ),
                    prof_b=(
                        "My decision was based on the transformative business impact of software technology:\n"
                        "• Industry relevance: Software provides the highest leverage for solving global business challenges.\n"
                        "• Analytical rigor: The curriculum instilled structured problem-solving and rigorous analytical capability.\n"
                        "• Professional alignment: It prepared me to deliver dependable value across enterprise IT environments."
                    ),
                    intern_b=(
                        "In school, building a simple HTML page made me realize I wanted to study computers:\n"
                        "• Curiosity: I wanted to understand how apps like Swiggy and YouTube handle millions of users.\n"
                        "• Lab projects: College lab sessions confirmed that building software is what I enjoy most.\n"
                        "• Ready to learn: Now I am eager to apply those classroom lessons to production code as an intern."
                    ),
                    key_pts=["Love for logic and building", "Data structures & problem solving", "Excitement to build real customer tools"],
                    why_works="Shows authentic passion rather than saying 'my parents forced me'. Connects academic choice to practical software impact.",
                    mistakes=["Saying 'I chose it only because IT salaries are high'", "Blaming parents or entrance exam rank"],
                    tip="Share a 1-sentence genuine memory of the first program or game that excited you."
                ),
            },

            # -------------------------------------------------------------
            # Q56: ADAPTING QUICKLY TO A MAJOR PROJECT CHANGE
            # -------------------------------------------------------------
            {
                "text": "Tell me about a time you had to adapt quickly to a major change in project requirements.",
                "slug": "adapting-quickly-to-major-project-change",
                "category": "conflict-failure",
                "role": None,
                "company": comps.get("swiggy"),
                "is_star_method": True,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "During our final year project, our faculty changed the database requirement from MySQL to MongoDB two weeks before submission:\n"
                        "• Stayed calm: Instead of complaining, our team held a 30-minute sync to plan the migration.\n"
                        "• Fast learnability: I spent two days reading the official Mongoose documentation and built a prototype schema.\n"
                        "• Result: We migrated all CRUD routes in 4 days and earned top marks for adaptability."
                    ),
                    exp_b=(
                        "When product strategy pivoted our payment provider mid-sprint to comply with RBI regulations:\n"
                        "• Adapter pattern: I refactored our payment layer using an interface adapter to isolate vendor-specific logic.\n"
                        "• Parallel execution: Swapped the underlying API SDK without touching frontend contract routes.\n"
                        "• Impact: Completed the migration 3 days ahead of the regulatory cutoff with zero downtime."
                    ),
                    tech_b=(
                        "Faced with sudden schema requirements, I leveraged contract-first design:\n"
                        "• Decoupled interfaces: Built an abstraction boundary using OpenAPI specifications.\n"
                        "• Automated regression: Ran automated integration tests to catch edge cases during the migration.\n"
                        "• Stability: Delivered the requirement shift with zero production bugs."
                    ),
                    simple_b=(
                        "When requirements change suddenly, I don't get frustrated:\n"
                        "• Listen carefully: Understand exactly what the new requirement is.\n"
                        "• Make a quick plan: Figure out what parts of the old code can be reused.\n"
                        "• Work step by step: Test the changes carefully to make sure nothing else breaks."
                    ),
                    prof_b=(
                        "Business agility requires embracing shifting priorities:\n"
                        "• Impact assessment: Evaluated delivery risks and aligned stakeholders on adjusted sprint scope.\n"
                        "• Phased rollout: Delivered the compliance-critical changes first, followed by secondary UI updates.\n"
                        "• Outcome: Maintained project momentum while satisfying organizational objectives."
                    ),
                    intern_b=(
                        "During my college project, our mentor asked us to switch from desktop to mobile-responsive layout:\n"
                        "• Fast upskilling: I learned Tailwind CSS mobile breakpoints over the weekend.\n"
                        "• Refactored components: Rebuilt our grid layouts to be fully fluid on smartphones.\n"
                        "• Positive outcome: Our app worked seamlessly on all screen sizes."
                    ),
                    key_pts=["No panic or complaints", "Fast self-learning of new tools", "Delivered on schedule with clean tests"],
                    why_works="Proves agility and emotional maturity. Startups and tech companies pivot frequently; candidates who adapt smoothly are highly prized.",
                    mistakes=["Complaining about management changing their minds", "Refusing to change code"],
                    tip="Mention a time when a library deprecation or mentor change forced a quick pivot.",
                    star={
                        "s": "Faculty mentor changed the database requirement from MySQL to MongoDB two weeks before submission.",
                        "t": "Migrate data models and API endpoints without delaying project submission.",
                        "a": "Learned Mongoose in 2 days, built a prototype, and migrated all CRUD routes.",
                        "r": "Completed migration in 4 days with zero broken routes; scored top marks."
                    }
                ),
            },

            # -------------------------------------------------------------
            # Q57: TEAMMATE GOING THROUGH PERSONAL PROBLEMS
            # -------------------------------------------------------------
            {
                "text": "What would you do if a teammate is going through personal difficulties and falling behind on their sprint tasks?",
                "slug": "teammate-personal-problems-missing-sprint-tasks",
                "category": "situational-judgment",
                "role": None,
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I believe in supporting teammates with empathy while protecting the project deadline:\n"
                        "• Check in privately: Have a quiet 1-on-1: 'Hey, I noticed you seem stressed; is everything okay?'\n"
                        "• Offer practical help: Offer to take over one or two of their pending tickets if my own work is on track.\n"
                        "• Keep lead in the loop: Encourage them to update our team lead so sprint estimates can be adjusted without shame."
                    ),
                    exp_b=(
                        "High-performing teams balance human empathy with delivery accountability:\n"
                        "• Private empathy sync: Validate their situation privately without prying into personal boundaries.\n"
                        "• Capacity re-balancing: Coordinate with the Scrum Master to redistribute non-critical backlog tasks.\n"
                        "• Psychological safety: Creating a culture where peers support each other builds long-term loyalty and high retention."
                    ),
                    tech_b=(
                        "I look at technical workload redistribution:\n"
                        "• Pair programming: Pair for an hour to help them finish complex blocker logic.\n"
                        "• Modular boundaries: Ensure their tickets have clear interface boundaries so another dev can assist without merge conflicts.\n"
                        "• Zero blame: Focus on sprint goal burndown rather than individual velocity policing."
                    ),
                    simple_b=(
                        "We are all humans, and anyone can have a hard time:\n"
                        "• Talk to them kindly: Ask how they are doing in private.\n"
                        "• Share the load: If I have finished my tasks, I happily take some of their work.\n"
                        "• Inform the lead: Make sure the manager knows gently so the team can adjust together."
                    ),
                    prof_b=(
                        "Organizational leadership requires empathetic professionalism:\n"
                        "• Confidential support: Respect privacy while offering enterprise support resources.\n"
                        "• Operational continuity: Reallocate deliverables to maintain client commitments without compromising team morale.\n"
                        "• Team resilience: A team that stands together during adversity demonstrates high organizational maturity."
                    ),
                    intern_b=(
                        "During our college project, our teammate lost their grandfather right before the midterm review:\n"
                        "• Stepped up: The rest of our team divided his slides and backend tasks among ourselves.\n"
                        "• Covered for him: We presented the project successfully and sent him our notes so he could grieve peacefully.\n"
                        "• Result: When he returned, he worked doubly hard to help us finish the final release."
                    ),
                    key_pts=["Private 1-on-1 check-in with empathy", "Rebalance workload without missing deadlines", "Protect team psychological safety"],
                    why_works="Shows high emotional intelligence (EQ). Recruiters want compassionate team players, not cold individualists.",
                    mistakes=["Complaining to the manager behind the peer's back", "Ignoring the issue and letting the sprint fail"],
                    tip="Share a real instance where you covered for a sick classmate or colleague.",
                    star={
                        "s": "Teammate suffered a personal loss right before an important project milestone.",
                        "t": "Deliver the project milestone while giving the teammate space to grieve.",
                        "a": "Divided their pending tasks among the remaining team and updated the mentor.",
                        "r": "Milestone delivered on time; teammate returned motivated and thankful."
                    }
                ),
            },

            # -------------------------------------------------------------
            # Q58: EXPECTATIONS FROM MANAGER IN FIRST SIX MONTHS
            # -------------------------------------------------------------
            {
                "text": "What are your expectations from your reporting manager during your first six months?",
                "slug": "expectations-from-manager-first-six-months",
                "category": "career-goals-fit",
                "role": None,
                "company": comps.get("infosys"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I look for clear expectations and regular constructive feedback:\n"
                        "• Clear milestones: Understanding what a 'successful first 90 days' looks like in terms of onboarding and commits.\n"
                        "• Bi-weekly 1-on-1s: A 15-minute sync to review my code review habits, areas to improve, and team alignment.\n"
                        "• My commitment: I will prepare for every sync, bring solutions, and act on feedback immediately."
                    ),
                    exp_b=(
                        "I look for strategic context and autonomous ownership:\n"
                        "• Business alignment: Clear visibility into organizational KPIs and product roadmaps so I can prioritize architectural choices.\n"
                        "• Candid retrospectives: Direct, two-way feedback on leadership impact, system bottlenecks, and team velocity.\n"
                        "• Trust and autonomy: Empowering me to own modules end-to-end with clear accountability."
                    ),
                    tech_b=(
                        "I value technical guardrails and architectural clarity:\n"
                        "• Quality standards: Clear coding guidelines, linting rules, and PR review expectations.\n"
                        "• Unblocking support: Eliminating cross-departmental bottlenecks when dependencies stall.\n"
                        "• Growth pathways: Challenging assignments that expand my systems and distributed backend skills."
                    ),
                    simple_b=(
                        "Here is what I hope for from my manager:\n"
                        "• Clear guidance: Tell me clearly what I should focus on learning first.\n"
                        "• Honest feedback: Point out my mistakes early so I can correct them and improve.\n"
                        "• Good communication: A manager I can approach without fear when I am stuck."
                    ),
                    prof_b=(
                        "I look for collaborative alignment and objective performance benchmarks:\n"
                        "• Defined performance metrics: Clear quarterly OKRs that map individual delivery to business goals.\n"
                        "• Professional development: Strategic guidance on developing leadership and technical competence.\n"
                        "• Open dialogue: A transparent working partnership founded on mutual accountability."
                    ),
                    intern_b=(
                        "As an intern, my primary expectation is mentorship and patience:\n"
                        "• Onboarding roadmap: A list of repos, documentation, and senior peers I can shadow.\n"
                        "• Regular check-ins: A quick weekly sync to make sure I am on the right learning path.\n"
                        "• My goal: Earn their trust so I can become an independent contributor."
                    ),
                    key_pts=["Clear 30/60/90 day milestones", "Bi-weekly constructive 1-on-1 feedback", "Two-way accountability and trust"],
                    why_works="Shows professional maturity. You don't expect hand-holding, but you value clear goals and feedback.",
                    mistakes=["Saying 'I expect my manager to solve all my coding bugs'", "Saying 'I don't need any manager'"],
                    tip="Mention bi-weekly 1-on-1 meetings as your preferred cadence for feedback."
                ),
            },

            # -------------------------------------------------------------
            # PUZZLE 7: CROSSING THE DESERT WITH A JEEP AND FUEL CANS
            # -------------------------------------------------------------
            {
                "text": "Puzzle: A jeep needs to cross a desert 1,000 km wide. The jeep's fuel tank holds 500 liters, and it consumes 1 liter of fuel per kilometer. You have unlimited fuel at the start base, but you cannot carry extra cans beyond the 500-liter tank. How can the jeep cross the desert by establishing fuel depots?",
                "slug": "puzzle-crossing-desert-jeep-fuel-cans",
                "category": "puzzles-analytical-riddles",
                "role": None,
                "company": comps.get("tcs"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "The trick is creating an intermediate fuel depot so the jeep can refuel midway:\n"
                        "• Problem: The jeep can only travel 500 km on one full tank, but the desert is 1,000 km wide.\n"
                        "• Solution: Build a fuel depot at 250 km! The jeep drives to 250 km, dumps fuel, drives back, and repeats.\n"
                        "• Optimal depot strategy: By setting up depots at 200 km and 500 km, the jeep stockpiles enough fuel to refuel and complete the final 500 km stretch with a full tank!\n"
                        "• Core insight: Storing fuel along the way solves distance problems that exceed single-tank capacity."
                    ),
                    exp_b=(
                        "We model this as a backward dynamic programming optimization:\n"
                        "• Stage 1 (Final 500 km): The jeep requires 500 liters at the 500 km mark to reach 1,000 km on a single tank.\n"
                        "• Stage 2 (Transiting to 500 km depot): Moving fuel forward requires multi-trip logistics where every 1 km costs $(2n - 1)$ liters of round-trip fuel.\n"
                        "• Harmonic progression: Fuel depot intervals follow a harmonic progression $D_i = \\frac{C}{2n - 1}$, optimizing fuel transfer efficiency at each stage."
                    ),
                    tech_b=(
                        "This is the classic Jeep problem (Banana/Camel puzzle) solved via recurrence relations:\n"
                        "• Capacity $C = 500$, Distance $D = 1000$.\n"
                        "• Each trip forward and back burns $2x$ fuel. To advance $k$ tankfuls forward, the consumption multiplier is $2k - 1$.\n"
                        "• Optimal intermediate checkpoints: Calculate depot locations that eliminate empty trips, ensuring the final leg starts with precisely $C$ fuel."
                    ),
                    simple_b=(
                        "Here is the simple idea:\n"
                        "• The jeep can only go 500 km on one tank, so it cannot cross in one go.\n"
                        "• The driver makes trips to the 250 km point, leaves fuel cans there, and returns to base for more fuel.\n"
                        "• Once enough fuel is stored at the 250 km mark, the jeep drives there, fills up completely, and drives all the way to the end!"
                    ),
                    prof_b=(
                        "This puzzle exemplifies logistics supply chain staging under resource constraints:\n"
                        "• Forward staging: Establishing intermediary stockpiles to support operations beyond operational radius.\n"
                        "• Transport overhead: Minimizing round-trip deadhead mileage to optimize fuel delivery ratios.\n"
                        "• Milestone delivery: Ensuring sufficient reserves at the final staging base for mission completion."
                    ),
                    intern_b=(
                        "I learned this puzzle during our campus aptitude workshops:\n"
                        "• Common mistake: People try driving straight and run out of gas at 500 km.\n"
                        "• Solution: You have to make multiple trips to build a fuel station partway through the desert.\n"
                        "• Takeaway: Breaking an impossible distance into smaller intermediate milestones makes it solvable."
                    ),
                    key_pts=["Cannot cross in one go (500L tank vs 1000km)", "Build intermediate fuel depots", "Refuel at depot for the final 500km sprint"],
                    why_works="Shows deep analytical problem-solving and supply chain thinking. Classic aptitude puzzle across TCS and Infosys.",
                    mistakes=["Claiming the jeep can coast or carry extra cans against the rules"],
                    tip="Draw a simple line from 0 to 1000 km showing the depot on paper."
                ),
            },

            # -------------------------------------------------------------
            # CRITICAL TECH 7: AUTHENTICATION VS AUTHORIZATION
            # -------------------------------------------------------------
            {
                "text": "What is the difference between Authentication (AuthN) and Authorization (AuthZ), and how do you explain it simply?",
                "slug": "authentication-vs-authorization-analogy",
                "category": "critical-engineering-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("amazon-india"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I explain it using the 'Airport & Boarding Pass' analogy:\n"
                        "• Authentication (Who are you?): At airport security, you show your government passport. They verify your identity. That is AuthN (proving who you are via password/OTP).\n"
                        "• Authorization (What can you do?): Having a passport doesn't let you enter the cockpit or first-class lounge! Your boarding pass determines what areas you are permitted to enter. That is AuthZ (permissions/roles like Admin vs User).\n"
                        "• In software: AuthN happens first (Login with email/password); AuthZ happens second (Can this user delete this post?)."
                    ),
                    exp_b=(
                        "In modern cloud systems, they represent identity verification versus permission enforcement:\n"
                        "• AuthN (Identity): Handled by Identity Providers (IdP) via OIDC/OAuth2 protocols (issuing JWTs or SAML tokens after verifying credentials, MFA, or biometrics).\n"
                        "• AuthZ (Permissions): Enforced via RBAC (Role-Based Access Control) or ABAC (Attribute-Based Access Control) at the API gateway or middleware level, validating token claims (e.g., `scope: admin:write`).\n"
                        "• Zero Trust: We authenticate identity continuously, but enforce granular least-privilege authorization at every service boundary."
                    ),
                    tech_b=(
                        "From a protocol and cryptographic standpoint:\n"
                        "• AuthN: Generates an identity token containing claims (`sub`, `iss`, `exp`) signed with the IdP's private key.\n"
                        "• AuthZ: Evaluates security policies against resource attributes. Implemented via Open Policy Agent (OPA) or policy engines evaluating `can(user, action, resource)`.\n"
                        "• Key pitfall: Never mix identity claims with authorization logic inside client-side tokens."
                    ),
                    simple_b=(
                        "Here is the easiest way to understand both:\n"
                        "• Authentication is like your College ID card: It proves you are a student at this college (Who you are).\n"
                        "• Authorization is like the Principal's office key: Just because you are a student doesn't mean you can open the Principal's office (What you are allowed to do).\n"
                        "• In websites: AuthN is typing your password. AuthZ is checking if you are allowed to click 'Delete Database'."
                    ),
                    prof_b=(
                        "Enterprise information security relies on this foundational distinction:\n"
                        "• Identity governance (AuthN): Ensures cryptographic verification of user identity through enterprise Single Sign-On (SSO) and multi-factor compliance.\n"
                        "• Access governance (AuthZ): Enforces the principle of least privilege through Role-Based Access Control (RBAC), mitigating data exposure risks.\n"
                        "• Regulatory alignment: Clear separation of AuthN and AuthZ is mandatory for SOC2 and ISO-27001 audit standards."
                    ),
                    intern_b=(
                        "When I built my first web app, I got confused between login and permissions:\n"
                        "• AuthN: Checking if the email and hashed password match in the database.\n"
                        "• AuthZ: Checking `if user.role == 'admin'` before letting them view financial reports.\n"
                        "• The lesson: Authentication verifies who is logged in; Authorization decides what buttons they are allowed to click."
                    ),
                    key_pts=["AuthN = Who you are (Passport / Login)", "AuthZ = What you can do (Boarding pass / Permissions)", "AuthN happens first, AuthZ happens second"],
                    why_works="The airport/passport analogy is globally recognized and technically accurate. Clear distinction between identity and permissions.",
                    mistakes=["Using AuthN and AuthZ interchangeably", "Forgetting that AuthN must succeed before AuthZ can run"],
                    tip="Mention JWT tokens or Role-Based Access Control (RBAC)."
                ),
            },
        ]

        total_q = 0
        total_a = 0

        for q_data in questions_data:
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
                f"Successfully seeded {total_q} questions with {total_a} answers!"
            )
        )
