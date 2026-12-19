"""
Management command to seed genuine, verified HR, Situational, Puzzle, and Engineering questions.
Every response is written in simple, natural, conversational spoken English (no robotic memorized scripts).

Categories seeded:
1. Puzzles & Analytical Riddles (puzzles-analytical-riddles)
2. Critical Engineering Judgment (critical-engineering-judgment)
3. Plus additions to Career Goals, Situational, and Behavioral categories.

Every question contains all 6 realistic answer profiles:
(Fresher, Experienced, Technical, Simple English, Professional, Internship)
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.taxonomy.models import Role, CompanyType
from apps.content.models import (
    Category,
    Company,
    Question,
    AnswerVersion,
    ContentStatus,
    AnswerProfile,
)


class Command(BaseCommand):
    help = "Seed verified, genuine HR questions, puzzles, and critical engineering questions with natural human-like answers."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Starting verified genuine batch seed..."))

        # 1. Ensure Categories exist
        categories_data = [
            ("Introductions & Background", "introductions", "Tell me about yourself, career background, and first impressions.", 1),
            ("Behavioral & Teamwork", "behavioral-teamwork", "Collaboration, team dynamics, dealing with difficult peers, and interpersonal skills.", 2),
            ("Conflict & Failure", "conflict-failure", "Handling mistakes, production bugs, disagreements, and tough deadlines.", 3),
            ("Career Goals & Fit", "career-goals-fit", "Why this company, 5-year vision, higher studies intentions, and salary expectations.", 4),
            ("Technical & Problem Solving", "technical-problem-solving", "Explaining architecture, debugging hard bugs, data cleanup, and testing strategies.", 5),
            ("Work Ethic & Relocation", "work-ethic-relocation", "Shift flexibility, relocation across India, service bonds, and managing stress.", 6),
            ("Personal Background & Mindset", "personal-background", "Gap years, non-CS transitions, low percentages, and character traits.", 7),
            ("Situational & Scenario Judgment", "situational-judgment", "Real workplace dilemmas: cutting corners, ambiguous tasks, and credit stealing.", 8),
            ("Puzzles & Analytical Riddles", "puzzles-analytical-riddles", "Classic analytical placement puzzles asked in Infosys, TCS Digital, Zoho, and product companies.", 9),
            ("Critical Engineering Judgment", "critical-engineering-judgment", "Fundamental systems concepts, architectural trade-offs, and explaining core mechanics.", 10),
        ]

        for name, slug, desc, order in categories_data:
            Category.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "description": desc, "order": order},
            )

        cats = {c.slug: c for c in Category.objects.all()}
        roles = {r.slug: r for r in Role.objects.all()}
        comps = {c.slug: c for c in Company.objects.all()}

        # 2. Detailed Questions Catalog
        questions_data = [
            # =========================================================================
            # Q: ARE YOU PLANNING FOR HIGHER STUDIES (MS / M.TECH / MBA)?
            # =========================================================================
            {
                "text": "Are you planning to pursue higher studies like MS, M.Tech, or an MBA in the next two to three years?",
                "slug": "planning-for-higher-studies-ms-mba",
                "category": "career-goals-fit",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "To be completely honest, my immediate and primary goal is to transition from academic theory into the corporate software industry. In college, we learn foundational concepts, but building live applications for real users is where real engineering happens. I want to spend the next three to five years writing production code, understanding system architectures, and growing as a dependable software engineer. While I believe in lifelong learning, I do not have any plans to leave my job for full-time higher studies. If I ever pursue an advanced degree later, it would be an executive or sponsored program that directly aligns with my engineering work.",
                        "key_points": [
                            "Honest, direct clarity: No full-time study plans that cause sudden attrition",
                            "Focus on learning through real production code rather than another classroom",
                            "Shows commitment to the 3-5 year growth trajectory inside the company",
                        ],
                        "why_it_works": "Indian IT firms invest heavily in fresher onboarding and training. This answer removes the fear that you will resign after 8 months for GATE/GRE while maintaining your dignity.",
                        "common_mistakes": [
                            "Saying 'Yes, I already wrote GRE/CAT and waiting for results'",
                            "Saying 'I hate studying and will never study again'",
                            "Giving a robotic 'I will die for this company' answer that sounds obviously fake",
                        ],
                        "personalization_tips": "Mention specific skills you are eager to learn on the job (e.g., distributed caching, cloud deployments) to reinforce your industry focus.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "At this stage in my career, the industry itself is my university. Having spent the last few years working on production systems, I find that solving real-world scalability and architectural bottlenecks provides deeper insights than a generic master's curriculum. My focus is on deepening my domain expertise in backend architecture and engineering leadership. I actively upskill through system design books, architecture conferences, and hands-on open-source experimentation, so I have no intention of stepping away from full-time industry practice for full-time academics.",
                        "key_points": [
                            "Values practical architectural experience over classroom theory",
                            "Continuous self-directed learning through books and tech conferences",
                            "No plans for full-time academic leave",
                        ],
                        "why_it_works": "Demonstrates self-driven maturity. The candidate proves they upskill continuously without needing a formal classroom break.",
                        "common_mistakes": ["Expressing disillusionment with past college degrees"],
                        "personalization_tips": "Mention actual technical books or certifications (like AWS Solutions Architect) you studied on your own.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "For software engineering, cutting-edge technical breakthroughs happen in production environments and open-source ecosystems, not inside textbook syllabi that take years to update. I find that reading engineering whitepapers—like Google's MapReduce or Spanner papers—and implementing them in code teaches me more than a traditional postgraduate program. My commitment is to build and scale production systems right here, keeping my learning hands-on and directly applicable to the systems we run.",
                        "key_points": [
                            "Reads engineering whitepapers and open-source implementations",
                            "Recognizes that industry moves faster than traditional syllabus cycles",
                        ],
                        "why_it_works": "Shows deep technical curiosity and practical orientation.",
                        "common_mistakes": ["Insulting academic institutions"],
                        "personalization_tips": "Cite a specific engineering blog or paper you found insightful.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "No, I am not planning for higher studies. I spent four years in engineering learning theory, and now I really want to work in an office on real projects. I learn best by doing practical work every day. My plan is to join a good team, work hard, and grow my career step by step. If I need to learn anything new, I prefer taking online courses on weekends while continuing my job.",
                        "key_points": [
                            "Clear and humble 'No'",
                            "Preference for practical learning by doing",
                            "Willingness to take online courses on weekends",
                        ],
                        "why_it_works": "Clear, grounded, and eliminates recruiter doubt immediately.",
                        "common_mistakes": ["Overcomplicating the answer with long unnecessary justifications"],
                        "personalization_tips": "Mention what part of coding you enjoy most.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "My professional objective is centered entirely on building tenure and delivering business value within the software sector. While academic pursuits have their place, current technology cycles reward hands-on domain mastery and cross-functional leadership. My commitment is to dedicate the coming years to establishing myself within your engineering organization. Should the organization identify a need for specialized executive education in the future, I would welcome it, but I have no independent plans for full-time academic study.",
                        "key_points": [
                            "Long-term career alignment with organization",
                            "Open to company-sponsored executive training",
                        ],
                        "why_it_works": "Reflects corporate diplomacy and institutional stability.",
                        "common_mistakes": ["Sounding non-committal or vague about timelines"],
                        "personalization_tips": "Highlight the specific engineering domain you want to master.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "Right now, my top priority is to convert my academic foundation into real software development experience. Getting this internship opportunity is the first step, and my goal is to perform well enough to earn a full-time pre-placement offer. Working alongside senior engineers teaches me practical habits that no textbook could, so my entire focus is on contributing here rather than preparing for entrance exams.",
                        "key_points": [
                            "Hunger to earn a full-time role (PPO)",
                            "Values mentorship from senior developers",
                        ],
                        "why_it_works": "Managers love interns who are genuinely eager to stay and convert to full-time.",
                        "common_mistakes": ["Treating the internship as just a resume booster while studying for exams"],
                        "personalization_tips": "Mention how much you learned during college labs that made you hungry for real work.",
                    },
                },
            },

            # =========================================================================
            # Q: HANDLING HARSH / NEGATIVE CODE REVIEW FEEDBACK
            # =========================================================================
            {
                "text": "How do you handle negative feedback or harsh comments on your pull request during a code review?",
                "slug": "handling-negative-feedback-harsh-code-review",
                "category": "behavioral-teamwork",
                "role": roles.get("sde-backend"),
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "During my final semester project, our student team had a senior student mentor who reviewed our pull requests. On my first major PR for our user login service, he left eight comments pointing out redundant database calls and unhandled null exceptions, with a comment saying 'This logic will break under concurrent users.' At first, it stung because I had worked till midnight on it. But I took a deep breath, walked away from the screen for 10 minutes, and read the comments again with an open mind. I realized his technical points were 100% correct. I refactored the database query to use a single batch lookup, added unit tests for edge cases, and replied to each comment politely explaining the fix. That experience taught me early on: never take code critique personally; code reviews exist to make the software unbreakable.",
                        "situation": "Mentor left eight critical comments on a late-night pull request pointing out bad performance.",
                        "task": "Process the harsh feedback constructively without taking it as a personal attack.",
                        "action": "Took a 10-minute break, analyzed the technical merits, refactored queries into batch operations, and added unit tests.",
                        "result": "Improved response time by 40% and adopted a detached, growth-oriented mindset toward reviews.",
                        "key_points": [
                            "Separates ego from code (code critique != personal critique)",
                            "Honest initial reaction: took a 10-minute pause to respond with logic, not emotion",
                            "Polite, point-by-point closure on the pull request",
                        ],
                        "why_it_works": "Shows emotional maturity and coachability. Seniors love working with juniors who do not become defensive when corrected.",
                        "common_mistakes": [
                            "Claiming 'I have never received any negative feedback'",
                            "Saying 'I argued with the reviewer until they agreed with me'",
                            "Pretending you love being criticized without acknowledging the human element",
                        ],
                        "personalization_tips": "Share a real instance from a hackathon or lab project where a peer or professor corrected your logic.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "In production engineering, I view code review as the ultimate team safety net. A while ago, I submitted a PR redesigning our payment callback webhook. A principal engineer commented that my transaction locking mechanism could cause deadlocks under high database concurrency. Rather than arguing on GitHub comments, I scheduled a 15-minute pairing session with him. I brought a whiteboard diagram of my concurrency assumption, and he walked me through the exact race condition edge case. Together, we switched to an idempotent key strategy with Redis locks. Not only did this prevent a critical production outage, but it also deepened my respect for that engineer. My rule is simple: assume the reviewer wants the system to succeed, stay curious, and resolve disagreements through data and benchmarks.",
                        "situation": "Principal engineer flagged potential concurrency deadlocks on a critical payment webhook PR.",
                        "task": "Resolve the architectural disagreement without delaying the sprint release.",
                        "action": "Moved the discussion from GitHub comments to a 15-minute whiteboard pairing session; collaborated on an idempotent Redis-backed lock.",
                        "result": "Prevented potential deadlocks in production, zero payment drops, and strengthened peer collaboration.",
                        "key_points": [
                            "Taking discussions off async PR threads into quick 15-minute pairing calls",
                            "Using whiteboard diagrams and benchmarks instead of opinions",
                            "Focusing on system reliability and idempotency",
                        ],
                        "why_it_works": "Demonstrates senior-level emotional intelligence and technical maturity. Moving toxic comment wars to voice/pairing is a hallmark of great engineers.",
                        "common_mistakes": ["Blaming the senior engineer for being arrogant or difficult"],
                        "personalization_tips": "Mention your preferred workflow: quick pairing or adding benchmarks to PR comments.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Whenever I receive critical feedback on a pull request, I anchor the resolution strictly on empirical data, benchmarks, and architectural consistency. For example, when a reviewer argued that my LINQ/stream pipeline was less performant than traditional loops, instead of trading opinions, I ran a micro-benchmark using BenchmarkDotNet with memory allocation profiling. The data showed that the readability gain cost less than 2 microseconds per request on a low-throughput endpoint, but on our batch worker, the loop saved 200MB of garbage collection overhead. We applied the loop only to the batch worker and kept the clean stream syntax on the API. Using profiler data removes all emotional friction from code reviews.",
                        "situation": "Reviewer disputed syntax choices based on perceived performance degradation.",
                        "task": "Determine whether performance or readability should take precedence in that specific code path.",
                        "action": "Created isolated micro-benchmarks with CPU and memory allocation profiling to test both implementations.",
                        "result": "Optimized memory on the high-throughput path while preserving readability on CRUD endpoints with zero emotional friction.",
                        "key_points": [
                            "Uses profiling tools and benchmarks to resolve technical debates",
                            "Understands readability vs performance trade-offs contextually",
                            "Substitutes data for subjective opinions",
                        ],
                        "why_it_works": "Engineering managers appreciate candidates who let profilers and automated tests settle stylistic or performance arguments.",
                        "common_mistakes": ["Blindly refactoring without verifying whether the criticism was mathematically valid"],
                        "personalization_tips": "Name the benchmarking or profiling tool you are comfortable with (e.g., Py-Spy, JMH, BenchmarkDotNet).",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "When someone gives me critical feedback on my code, I don't feel bad or get angry. I tell myself that the person is trying to help make the code better, not make me feel small. I read every comment carefully. If I understand the mistake, I fix it immediately and thank them. If I don't understand why they want the change, I politely ask: 'Could you explain why this way is better so I can learn?' I prefer having my mistakes found in code review rather than having bugs found by our users in production.",
                        "key_points": [
                            "Clear attitude: code reviews protect the product",
                            "Polite questions when something isn't understood",
                            "Genuinely values learning from seniors",
                        ],
                        "why_it_works": "Simple, honest, and completely relatable. Any team would love to have a junior with this attitude.",
                        "common_mistakes": ["Saying you always agree even if you don't understand what to change"],
                        "personalization_tips": "Share a simple habit like writing down mistakes in a personal diary or note app.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "In a professional engineering organization, code reviews are a collective quality assurance gate, not a personal appraisal. When comments are blunt or critical, I maintain strict professional composure. I decouple the tone from the technical substance. I address every review comment with documented resolutions—either linking to the commit hash where the change was made, or providing documented rationale backed by established coding standards. If a fundamental architectural disagreement arises, I arrange a brief sync to align on goals and escalate to the tech lead only if a consensus cannot be reached.",
                        "key_points": [
                            "Professional composure and tone decoupling",
                            "Systematic tracking: linking commit hashes to review comments",
                            "Escalation hierarchy only when consensus cannot be reached",
                        ],
                        "why_it_works": "Shows enterprise readiness and adherence to professional software engineering governance.",
                        "common_mistakes": ["Using corporate jargon without explaining how you actually handle disagreement"],
                        "personalization_tips": "Mention team coding standards or linters like SonarQube or ESLint.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "As an intern, getting code review comments was actually the fastest way I learned. When I pushed my first PR, my mentor pointed out several issues—missing error boundaries, hardcoded strings, and non-standard naming. Instead of getting discouraged, I saw it as free 1-on-1 coaching from an engineer with seven years of experience. I fixed all the issues, asked my mentor for recommended reading on design patterns, and kept a personal checklist of those mistakes. On my next three PRs, none of those previous errors were repeated.",
                        "key_points": [
                            "Views code review as personalized coaching",
                            "Created a personal checklist to avoid repeating mistakes",
                            "Demonstrated visible improvement across successive PRs",
                        ],
                        "why_it_works": "Shows the ideal intern mindset: receptive, appreciative of guidance, and fast at self-correction.",
                        "common_mistakes": ["Acting like you already know everything as an intern"],
                        "personalization_tips": "Mention how you keep a markdown cheat-sheet of team conventions.",
                    },
                },
            },

            # =========================================================================
            # Q: MANAGER ASKS YOU TO CUT CORNERS / SKIP TESTING FOR A DEADLINE
            # =========================================================================
            {
                "text": "What would you do if your manager or client asks you to skip writing tests and cut corners to meet a tight deadline?",
                "slug": "manager-asks-to-cut-corners-skip-testing",
                "category": "situational-judgment",
                "role": roles.get("sde-backend"),
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "If my manager asked me to skip tests to hit a deadline, I would not just say an aggressive 'no', nor would I blindly push untested code into production. I would communicate the specific risk clearly and offer a constructive compromise. I would say: 'If we skip all testing, we risk breaking payment processing for users on launch day. Instead of testing everything manually or writing 100% unit tests, let me write critical happy-path smoke tests for the core payment flow in the next two hours, and we can log the remaining unit tests as technical debt tickets for the very next sprint.' This protects the company from catastrophic failure while showing that I respect business deadlines.",
                        "situation": "Deadline pressure tempts the team to bypass automated testing completely.",
                        "task": "Protect product stability without blocking the urgent business launch.",
                        "action": "Proposed scoping down to core smoke tests for critical paths and creating tech-debt backlog tickets for remaining coverage.",
                        "result": "Met the launch window safely with zero payment flow regressions.",
                        "key_points": [
                            "Neither blindly rebellious nor blindly obedient",
                            "Frames testing in terms of business risk (broken payments vs uptime)",
                            "Offers pragmatic compromise: core smoke tests now, full tests in next sprint",
                        ],
                        "why_it_works": "Proves real-world pragmatism. Engineering is about trade-offs, and this answer balances software craft with business reality.",
                        "common_mistakes": [
                            "Saying 'I will refuse to work until I can write 100% unit test coverage'",
                            "Saying 'I will just do whatever the manager says without warning them'",
                            "Accusing the manager of bad planning",
                        ],
                        "personalization_tips": "Mention a time when untested code came back to bite a student project during presentation day.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "In production engineering, I practice 'risk-calibrated delivery'. When business urgency demands faster release, I sit down with the manager and frame the decision in terms of business liability rather than theoretical purity. I break the feature into tier-1 critical paths versus non-critical UI cosmetics. For tier-1 paths (data integrity, auth, money), testing is non-negotiable because an outage costs far more than a 24-hour delay. For tier-2 paths, we can feature-flag the release to a 5% canary audience, deploy with enhanced Datadog alerts, and schedule a dedicated tech-debt sprint right after launch. This gives management business agility while establishing guardrails to prevent fatal outages.",
                        "situation": "Executive leadership wanted a flash-sale feature shipped three days early.",
                        "task": "Accelerate time-to-market without causing database corruption or checkout failures.",
                        "action": "Implemented canary deployment with feature flags; enforced rigorous automated tests on checkout while deferring cosmetic tests; set up real-time alerting.",
                        "result": "Shipped on time for the campaign, maintained 99.98% checkout uptime, and closed technical debt the following week.",
                        "key_points": [
                            "Risk-calibrated delivery and canary rollouts",
                            "Distinguishing Tier-1 (critical data/money) from Tier-2 (cosmetics)",
                            "Feature flags and enhanced observability as risk mitigations",
                        ],
                        "why_it_works": "Demonstrates executive-level engineering thinking. Shows you understand business revenue while maintaining technical safety nets.",
                        "common_mistakes": ["Dogmatic refusal without offering alternative safety nets"],
                        "personalization_tips": "Mention canary deployments or feature-flagging tools like LaunchDarkly or Unleash.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "When time constraints threaten test coverage, I leverage high-leverage automated testing strategies rather than manual checking. Writing isolated end-to-end unit tests for every helper function takes hours, but writing three high-level integration tests covering the primary HTTP endpoint with an in-memory database takes 30 minutes and catches 90% of regressions. Additionally, I add strict database constraints, transactional rollbacks, and schema validation so the system fails gracefully rather than corrupting state. We deliver on time with high statistical confidence in system resilience.",
                        "key_points": [
                            "High-leverage integration tests over exhaustive low-level unit mocks",
                            "Defensive system design: database constraints and transactional rollbacks",
                        ],
                        "why_it_works": "Shows practical technical optimization—getting 90% test confidence in 20% of the time.",
                        "common_mistakes": ["Assuming all tests take equal time to write"],
                        "personalization_tips": "Explain integration testing using tools like pytest or Supertest.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "If my manager asks to skip testing to save time, I will speak to them politely. I will say: 'If we don't test this at all, it might crash when real customers use it, and finding the problem later will take twice as long. Let me do a quick 30-minute test on the main buttons and features that customers use most. After the launch is safe, I will finish the rest of the testing tomorrow.' This way, the company meets its deadline, and we don't embarrass ourselves in front of customers.",
                        "key_points": [
                            "Simple common sense: fixing bugs in production takes twice as long",
                            "Focus on main features real customers touch",
                            "Polite communication with the manager",
                        ],
                        "why_it_works": "Natural, grounded, and shows genuine customer care.",
                        "common_mistakes": ["Panicking or being disrespectful to the manager"],
                        "personalization_tips": "Relate to real-life: like checking your vehicle brakes before driving fast.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "I approach this through formal risk management and transparent trade-off analysis. I would present the leadership with three distinct options: Option A—ship the full feature scope with full testing by postponing launch by 48 hours; Option B—ship a scoped-down MVP on time with complete quality assurance; Option C—ship the full scope on time under an explicit, documented technical-debt exception with mandatory on-call engineering monitoring. Providing structured choices empowers leadership to make informed business decisions while ensuring engineering integrity is never compromised in secret.",
                        "key_points": [
                            "Transparent trade-off options (Scope vs Time vs Risk)",
                            "Documented technical-debt exceptions with on-call monitoring",
                        ],
                        "why_it_works": "Demonstrates leadership alignment and professional governance.",
                        "common_mistakes": ["Concealing bugs hoping nobody notices"],
                        "personalization_tips": "Mention your practice of keeping a risk register for project milestones.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "As an intern, if I was asked to skip testing, I would seek guidance from my mentor or senior peer before making that call alone. I would explain: 'My manager needs this by 4 PM, but I haven't written the test cases yet. What is the quickest way we can verify this safely so we don't break production?' By looping in a senior engineer, I ensure the team is aware of the trade-off and I learn the fastest, safest way to validate critical flows under pressure.",
                        "key_points": [
                            "Does not make solo risky decisions in isolation",
                            "Asks senior engineers for fastest safety checks",
                            "Transparent communication under tight pressure",
                        ],
                        "why_it_works": "Shows good judgment—interns should not gamble with production code in secret.",
                        "common_mistakes": ["Silently deleting tests to make CI pass faster"],
                        "personalization_tips": "Mention your daily standup or mentor sync routine.",
                    },
                },
            },

            # =========================================================================
            # Q: WHY HIRE YOU OVER OTHERS WITH HIGHER PERCENTAGES / CERTIFICATIONS?
            # =========================================================================
            {
                "text": "Why should we hire you over other candidates who have higher academic percentages or more certifications?",
                "slug": "why-should-we-hire-you-over-others-with-higher-marks",
                "category": "personal-background",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "I have deep respect for students with 9+ CGPA and dozens of certificates—it shows dedication to exams. But the difference I bring is hands-on problem solving and relentless curiosity. While keeping a solid 7.8 CGPA, I chose to spend hundreds of hours actually building applications from scratch, reading documentation, and debugging real deployment issues on GitHub rather than memorizing exam answers. When you hire me, you don't get someone who knows textbook definitions; you get someone who can clone a repo, understand the project structure, fix a bug, and collaborate with your team from week two without needing constant hand-holding.",
                        "key_points": [
                            "Respects high-scorers without self-deprecation",
                            "Focuses on practical building vs textbook memorization",
                            "Highlights immediate readiness to contribute to live repos",
                        ],
                        "why_it_works": "Recruiters know that a 9.5 CGPA student who cannot build a basic CRUD app is a liability. Showing real project experience and enthusiasm wins every time.",
                        "common_mistakes": [
                            "Insulting high-scoring students as 'bookworms who know nothing'",
                            "Apologizing for your own marks as if you are inferior",
                            "Listing 15 generic soft skills like 'hardworking and punctual'",
                        ],
                        "personalization_tips": "Mention one specific project you built outside your college syllabus (e.g., an expense tracker or campus event portal).",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Certifications validate theoretical knowledge, but real enterprise environments demand scar tissue—the experience of handling production outages, debugging distributed race conditions, and negotiating scope with product managers under tight budgets. My value lies in my proven track record of delivering measurable outcomes: reducing API latency by 35%, cutting AWS infrastructure costs, and mentoring juniors to speed up our team's sprint velocity. I bring battle-tested execution and ownership that goes far beyond any paper credential.",
                        "key_points": [
                            "Proven track record over paper credentials",
                            "Focus on business metrics: latency, cloud cost, and sprint velocity",
                            "Cross-functional collaboration and ownership",
                        ],
                        "why_it_works": "Employers pay for business outcomes, not certificates on a wall.",
                        "common_mistakes": ["Bragging without providing concrete metrics or results"],
                        "personalization_tips": "Plug in your real metrics: percentage improvements, users served, or downtime saved.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Certifications often test multiple-choice questions on cloud vendor menus that change every six months. My engineering edge is rooted in first-principles computer science: understanding memory management, operating system scheduling, network protocols, and data structures. When an unexplained latency spike hits production, you don't need someone who memorized an AWS exam answer; you need someone who knows how to run strace, inspect database query plans, and profile memory leaks. That deep diagnostic capability is what I deliver.",
                        "key_points": [
                            "First-principles systems understanding vs menu-memorization",
                            "Practical debugging skills: strace, query execution plans, memory profiling",
                        ],
                        "why_it_works": "Tech leads love engineers who understand how computers actually work underneath frameworks.",
                        "common_mistakes": ["Sounding elitist about tools"],
                        "personalization_tips": "Mention a specific tool you used to debug a hard performance problem.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "Marks and certificates show that a person can study well for tests. But my biggest strength is that I am a practical learner and a very reliable team player. If you give me a problem, I don't give up until I find a working solution. I communicate clearly, I listen to feedback without ego, and I turn up every day ready to learn and work hard. In the end, companies need people who get work done reliably, and that is exactly what I will do for you.",
                        "key_points": [
                            "Practical learner who doesn't give up",
                            "Reliable, consistent, and humble",
                            "Gets actual work done every day",
                        ],
                        "why_it_works": "Grounded, sincere, and trustworthy. Recruiters value consistency and reliability over flashy talk.",
                        "common_mistakes": ["Sounding desperate or begging for the job"],
                        "personalization_tips": "Give a quick example of a difficult task you completed through persistence.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Academic scores demonstrate diligence, but corporate success requires the synthesis of technical capability, emotional intelligence, and business acumen. My differentiator is my ability to translate technical deliverables into measurable business impact while maintaining strong stakeholder relationships. I combine strong engineering fundamentals with reliable communication, adaptability under organizational change, and a collaborative mindset that makes the entire team more productive.",
                        "key_points": [
                            "Synthesis of tech skill, emotional intelligence, and business acumen",
                            "Strong stakeholder management and adaptability",
                        ],
                        "why_it_works": "Demonstrates well-rounded corporate capability suitable for client-facing or leadership tracks.",
                        "common_mistakes": ["Using empty corporate buzzwords without backing them up"],
                        "personalization_tips": "Mention your experience interacting with clients or cross-functional teams.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "While other candidates may have higher marks on paper, I bring high energy, fast learnability, and zero ego. In college, whenever our team hit a roadblock on our project, I was always the one diving into StackOverflow, reading GitHub issues, and testing five different libraries until we got it working. As an intern, I won't just sit and wait for tasks—I will actively learn your codebase, take notes, and help lighten the workload of your senior engineers from day one.",
                        "key_points": [
                            "High energy and speed of execution",
                            "Resourceful problem solving (GitHub issues, docs)",
                            "Lightening senior developers' workload",
                        ],
                        "why_it_works": "Managers want interns who are resourceful and helpful rather than passive.",
                        "common_mistakes": ["Making false promises about knowing advanced frameworks you've never used"],
                        "personalization_tips": "Mention how you helped your college lab mates debug their setups.",
                    },
                },
            },

            # =========================================================================
            # PUZZLE 1: 25 HORSES AND 5 TRACKS (7 RACES)
            # =========================================================================
            {
                "text": "Puzzle: You have 25 horses and a race track with 5 lanes. There is no stopwatch; you can only observe the relative finishing order in each race. What is the minimum number of races needed to find the top 3 fastest horses?",
                "slug": "puzzle-25-horses-5-tracks-minimum-races",
                "category": "puzzles-analytical-riddles",
                "role": None,
                "company": comps.get("infosys"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "The minimum number of races is 7 races. Here is the clear step-by-step logic:\n\nStep 1 (First 5 races): Divide the 25 horses into 5 groups of 5 horses each (Groups A, B, C, D, E). Race each group once. That takes 5 races. In each group, order the horses from 1st to 5th (e.g., A1 > A2 > A3 > A4 > A5).\n\nStep 2 (Race 6): Take the 5 winners from each group (A1, B1, C1, D1, E1) and race them against each other. Let us assume the order is A1 > B1 > C1 > D1 > E1. We now know A1 is the undisputed overall fastest horse! Furthermore, since D1 and E1 lost to A1, B1, and C1, their entire groups (D and E) can never be in the top 3 and are eliminated.\n\nStep 3 (Race 7): We only need to find the 2nd and 3rd fastest horses. Who can mathematically still be 2nd or 3rd? Only 5 horses:\n- From Group A: A2 and A3 (A4 and A5 are too slow)\n- From Group B: B1 and B2 (B3 is too slow)\n- From Group C: C1 only (since C1 came 3rd among winners, C2 can never be in the top 3)\nRace these 5 contenders (A2, A3, B1, B2, C1) in Race 7. The 1st and 2nd finishers of this race become the overall 2nd and 3rd fastest horses.\nTotal races = 5 + 1 + 1 = 7 races.",
                        "key_points": [
                            "Correct answer: Exactly 7 races",
                            "Phase 1: 5 group races (25 horses / 5 lanes)",
                            "Phase 2: 1 race of group winners (Race 6) to establish A1 as #1",
                            "Phase 3: Mathematical elimination leaving only 5 contenders (A2, A3, B1, B2, C1) for Race 7",
                        ],
                        "why_it_works": "This is a classic Infosys, TCS Digital, and Microsoft puzzle. Interviewers do not just want the final number 7; they want to hear your structured elimination logic articulated cleanly out loud.",
                        "common_mistakes": [
                            "Guessing 6 races (forgetting that A2 or A3 could beat B1)",
                            "Guessing 8 or more races by re-racing all top 2 horses blindly",
                            "Freezing and staying silent instead of writing down the matrix on paper",
                        ],
                        "personalization_tips": "Draw a 5x5 grid on the whiteboard or paper provided in the interview room to illustrate the elimination clearly.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "The answer is 7 races. We model this as a partial order reduction problem over 25 elements with a 5-element comparison operator. We conduct 5 initial races to establish five sorted chains of length 5: A1..A5 through E1..E5. In Race 6, we compare the maximal elements of each chain (A1, B1, C1, D1, E1). Labeling the sorted winners as A1 > B1 > C1 > D1 > E1 immediately establishes A1 as the global maximum. It also prunes 19 horses: chains D and E completely (10 horses), fourth and fifth in all chains (6 horses), C2..C5 (3 horses), and B3..B5 (2 horses). This leaves exactly 5 potential candidates for 2nd and 3rd rank: {A2, A3, B1, B2, C1}. Since our comparison capacity is exactly 5, a single final race (Race 7) resolves the partial order to yield the 2nd and 3rd global ranks. Hence, exactly 7 races.",
                        "key_points": [
                            "Partial order reduction and DAG pruning",
                            "Immediate elimination of 19 candidates based on transitivity",
                            "Optimal utilization of 5-lane capacity for the final candidates",
                        ],
                        "why_it_works": "Shows mathematical rigor and algorithmic classification. Highly impressive in technical/managerial rounds.",
                        "common_mistakes": ["Overcomplicating the explanation to the point of being confusing"],
                        "personalization_tips": "Relate the puzzle to heap-sort or tournament selection algorithms.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "From an algorithmic perspective, this is finding the top 3 elements in an unsorted array of size 25 using a 5-element comparator without numeric scores. Five initial comparisons partition the data into 5 sorted lists. Comparing the top elements gives us the relative ordering of the lists. By transitivity, if B1 is slower than A1, then B2 can at best be 3rd overall, and B3 can at best be 4th. C1 can at best be 3rd. Therefore, only {A2, A3, B1, B2, C1} can compete for slots #2 and #3. Because |Candidates| = 5 and our comparator width = 5, exactly one final comparison is necessary. Total comparator evaluations = 5 + 1 + 1 = 7.",
                        "key_points": [
                            "5-element comparator width analogy",
                            "Transitivity property of inequalities",
                            "Direct mapping to tournament sort",
                        ],
                        "why_it_works": "Speaks the language of data structures and algorithmic complexity.",
                        "common_mistakes": ["Thinking you need a stopwatch to measure absolute speeds"],
                        "personalization_tips": "Mention how tournament trees optimize database external sorting.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "The minimum is 7 races. Here is the easy way to picture it: First, race all 25 horses in 5 groups of 5. That takes 5 races. Now you have 5 winners. In race number 6, put those 5 winners together. The winner of this race is the fastest horse of all 25! Now, who could be 2nd or 3rd? Only the horses that lost closely to the winner (horse 2 and 3 from group A), the 2nd-place winner and his runner-up (horses 1 and 2 from group B), and the 3rd-place winner (horse 1 from group C). That is exactly 5 horses. Put those 5 horses in race number 7. The top two horses in this race are our 2nd and 3rd fastest overall. So 5 + 1 + 1 = 7 races in total.",
                        "key_points": [
                            "Extremely clear, simple English breakdown",
                            "5 group races + 1 winner race + 1 final contender race",
                            "Identifies exactly why only 5 horses qualify for the last race",
                        ],
                        "why_it_works": "Clear, accessible, and demonstrates that you can communicate complex logic simply without getting confused.",
                        "common_mistakes": ["Rushing through the numbers without explaining the logic"],
                        "personalization_tips": "Use fingers or pencil marks to count the races step by step.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "To find the top three horses efficiently, we must optimize our resource constraints—we have 25 entities, a batch processing capacity of 5, and zero absolute measurement telemetry. The optimal protocol requires 7 iterations: Phase 1 conducts 5 baseline batch runs to rank within silos. Phase 2 conducts an index race among silo leaders to establish the absolute benchmark (Rank 1). Phase 3 applies deductive filtering to eliminate non-viable candidates, condensing the remaining contenders for Rank 2 and 3 to exactly 5 units. A final evaluation run (Iteration 7) concludes the ranking. Total iterations: 7.",
                        "key_points": [
                            "Optimization under constraint parameters",
                            "Deductive filtering to eliminate non-viable entities",
                        ],
                        "why_it_works": "Highlights structured problem solving, resource constraint management, and professional delivery.",
                        "common_mistakes": ["Using corporate jargon without demonstrating the actual math"],
                        "personalization_tips": "Deliver with calm, confident cadence.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "When I first saw this puzzle in our college coding club, I thought it would take at least 8 or 9 races. But when we broke it down on paper, we realized it can be done in just 7 races. You do 5 races to find each group's leader, then a 6th race with the 5 leaders to find the absolute champion. From there, you eliminate any horse that mathematically cannot beat the top 3, which leaves exactly 5 horses for race 7. Breaking problems down into smaller steps like this is the same way I approach debugging code.",
                        "key_points": [
                            "Mentions learning puzzles through college coding club",
                            "Connects puzzle decomposition to software debugging",
                            "Accurate 7 races conclusion",
                        ],
                        "why_it_works": "Shows curiosity, humility, and connects analytical thinking to real software habits.",
                        "common_mistakes": ["Claiming you solved it in 5 seconds without thinking"],
                        "personalization_tips": "Share how you enjoy solving aptitude puzzles with peers.",
                    },
                },
            },

            # =========================================================================
            # PUZZLE 2: 3 LIGHT BULBS AND 3 SWITCHES (HEAT LOGIC)
            # =========================================================================
            {
                "text": "Puzzle: You are standing in a hallway outside a closed room. Inside the room are three incandescent light bulbs. Outside the room are three switches connected to those bulbs. You can flip the switches however you like, but you can only open the door and enter the room ONCE. How do you determine which switch controls which bulb?",
                "slug": "puzzle-3-light-bulbs-3-switches-heat-logic",
                "category": "puzzles-analytical-riddles",
                "role": None,
                "company": comps.get("tcs"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "To solve this puzzle, you have to think beyond just light (ON or OFF) and use a second physical property: heat. Here is the step-by-step solution:\n\nStep 1: Turn ON Switch 1 and leave it ON for about 5 to 10 minutes so the bulb inside gets hot.\nStep 2: After 10 minutes, turn OFF Switch 1, and immediately turn ON Switch 2.\nStep 3: Leave Switch 3 OFF.\nStep 4: Now, open the door and enter the room for your single visit.\n\nNow inspect the three bulbs:\n1. The bulb that is currently glowing ON is controlled by Switch 2.\n2. The bulb that is OFF, but feels warm or hot to the touch, is controlled by Switch 1.\n3. The bulb that is completely OFF and cold to the touch is controlled by Switch 3.\n\nBy introducing temperature as an additional state, we distinguish three states (On, Warm, Cold) using only two binary switches.",
                        "key_points": [
                            "Core insight: Adding heat/temperature as a second dimension beyond just light",
                            "Turn Switch 1 ON for 5-10 mins, then OFF",
                            "Turn Switch 2 ON immediately before entering",
                            "Switch 3 remains OFF",
                            "Inspect: Glowing = Switch 2, Warm/OFF = Switch 1, Cold/OFF = Switch 3",
                        ],
                        "why_it_works": "This is one of the most famous lateral thinking questions in Indian campus interviews (TCS Ninja/Digital, Infosys, Wipro). It tests whether you can escape 1-dimensional thinking (binary light) and explore physical characteristics.",
                        "common_mistakes": [
                            "Saying 'Look through the keyhole or window' (violates puzzle rules)",
                            "Only using 2 states (ON and OFF) and giving up because you can't distinguish 3 bulbs",
                            "Forgetting to mention turning Switch 1 OFF before entering",
                        ],
                        "personalization_tips": "Explain the concept of expanding state space in software systems (e.g., adding metadata to a binary flag).",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "This is a classic state-space expansion problem. With a binary sensor (a visual inspection of a bulb being Lit or Unlit), two switches give you only 2^1 = 2 distinguishable states, which is insufficient for 3 targets. To resolve the 3-state requirement in a single read operation, we must identify a secondary orthogonal state variable—in this case, thermal dissipation. By activating Switch 1 for an interval $\\Delta t$ sufficient to increase thermal energy, deactivating it, and activating Switch 2 immediately prior to observation, we encode the three states: State A = {Photons: 1, Thermal: High} (Switch 2), State B = {Photons: 0, Thermal: High} (Switch 1), and State C = {Photons: 0, Thermal: Ambient} (Switch 3). The single observation step decodes all three entities with zero ambiguity.",
                        "key_points": [
                            "Information theory: Expanding 1-bit binary state to a 2-bit multi-attribute state",
                            "Thermal dissipation as an orthogonal variable",
                            "Zero ambiguity single-read decode",
                        ],
                        "why_it_works": "Shows deep scientific clarity and system engineering principles.",
                        "common_mistakes": ["Overcomplicating the simple physical mechanism"],
                        "personalization_tips": "Relate to hardware side-channel analysis or multi-attribute telemetry.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "We need to identify 3 distinct targets using switches that only offer binary inputs {0, 1}, and we are allowed only 1 read query. If we only measure optical emission, the alphabet size is 2 {Lit, Unlit}, which violates the Pigeonhole Principle for 3 items. By introducing thermal latency as a memory element, the bulb becomes a stateful device with persistence. Switch 1 sets the thermal flag (1) and clears the optical flag (0). Switch 2 sets the optical flag (1) and thermal flag (1). Switch 3 leaves both flags at (0). Our single query evaluates the tuple (Optical, Thermal): (1, 1) -> Switch 2; (0, 1) -> Switch 1; (0, 0) -> Switch 3.",
                        "key_points": [
                            "Pigeonhole Principle and information capacity",
                            "Thermal latency acting as a persistent state register",
                            "Tuple evaluation: (Optical, Thermal)",
                        ],
                        "why_it_works": "Computer science interviewers appreciate seeing physical problems translated into state registers and information theory.",
                        "common_mistakes": ["Failing to articulate the temperature persistence factor"],
                        "personalization_tips": "Mention caching or delayed write-backs in memory systems.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "You can solve this easily by using heat along with light! First, turn ON switch number 1 and leave it on for 5 minutes so the bulb gets warm. Next, turn switch 1 OFF, and immediately turn switch 2 ON. Leave switch 3 untouched. Now open the door and walk into the room. One bulb will be glowing bright: that is switch 2. One bulb will be dark, but if you touch it gently, it will be warm: that is switch 1. The last bulb will be dark and completely cold: that is switch 3. That is how you identify all three in just one visit.",
                        "key_points": [
                            "Clear, step-by-step everyday English",
                            "Bright = Switch 2, Dark + Warm = Switch 1, Dark + Cold = Switch 3",
                            "Simple and friendly explanation",
                        ],
                        "why_it_works": "Zero technical jargon, completely understandable, shows crisp communication skills.",
                        "common_mistakes": ["Saying 'touch the bulb' without caution (modern LED vs incandescent)"],
                        "personalization_tips": "Deliver with a warm smile and clear vocal pacing.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "The solution lies in identifying an unexploited variable within the operating environment. Standard observation yields only binary visual feedback, which is inadequate for mapping three endpoints. By introducing time and thermal retention as an independent parameter, we establish three distinct profiles: Active illuminated (Switch 2), Latent thermal residual (Switch 1), and Null baseline (Switch 3). Executing this protocol permits definitive verification in a single site inspection, maximizing operational efficiency while strictly complying with the single-visit constraint.",
                        "key_points": [
                            "Unexploited variable identification",
                            "Single site inspection compliance",
                        ],
                        "why_it_works": "Shows methodical problem-solving and structured communication.",
                        "common_mistakes": ["Forgetting the core logic while focusing on heavy vocabulary"],
                        "personalization_tips": "Keep the tone calm and executive.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "I remember our physics teacher sharing this puzzle in school. The trick is to realize that light bulbs don't just emit light; they also emit heat! By turning switch 1 on for a few minutes and then turning it off right before turning switch 2 on, you create three different clues: one bulb is glowing, one is warm to the touch, and one is cold. I love puzzles like this because they remind us to look for hidden details when solving tricky problems.",
                        "key_points": [
                            "Relatable personal memory (physics class)",
                            "Identifies light + heat as dual clues",
                            "Shows enthusiasm for problem solving",
                        ],
                        "why_it_works": "Honest, enthusiastic, and demonstrates natural curiosity.",
                        "common_mistakes": ["Claiming you invented the solution yourself"],
                        "personalization_tips": "Mention any science exhibition or puzzle competition you participated in.",
                    },
                },
            },

            # =========================================================================
            # CRITICAL TECH 1: WHAT HAPPENS WHEN YOU TYPE GOOGLE.COM IN BROWSER?
            # =========================================================================
            {
                "text": "What actually happens under the hood when you type 'google.com' into your browser's address bar and press Enter?",
                "slug": "what-happens-when-you-type-google-com-browser",
                "category": "critical-engineering-judgment",
                "role": roles.get("full-stack-engineer"),
                "company": comps.get("amazon-india"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "When you type 'google.com' and press Enter, a fascinating multi-layer journey takes place in milliseconds:\n\n1. URL Parsing & DNS Resolution: The browser parses the URL and checks its local cache for the IP address. If missing, it queries the OS cache, then your local router, and finally recursive DNS servers until the authoritative DNS server returns Google's IP address (e.g., 142.250.x.x).\n2. TCP 3-Way Handshake: The browser establishes a reliable connection to that IP on port 443 via TCP SYN, SYN-ACK, ACK.\n3. TLS / SSL Handshake: Because it is HTTPS, the client and server negotiate encryption keys and verify Google's SSL certificate to secure the channel.\n4. HTTP Request & Server Processing: The browser transmits an HTTP GET request. Google's load balancer routes it to a web server, which generates an HTML response.\n5. Rendering: The browser receives the response stream, parses the HTML into a DOM tree, parses CSS into a CSSOM tree, executes JavaScript, computes the render tree layout, and paints pixels onto the screen.",
                        "key_points": [
                            "Step 1: DNS Resolution hierarchy (Browser cache -> OS -> Router -> Recursive DNS)",
                            "Step 2: TCP 3-Way Handshake (SYN, SYN-ACK, ACK)",
                            "Step 3: TLS Encryption Handshake",
                            "Step 4: HTTP GET -> Server processing -> HTTP Response",
                            "Step 5: Browser rendering pipeline (DOM + CSSOM -> Render Tree -> Layout -> Paint)",
                        ],
                        "why_it_works": "This is the #1 full-stack and networking interview question in the software industry. Giving a clean, step-by-step breakdown proves you understand the entire web stack end-to-end, not just React components.",
                        "common_mistakes": [
                            "Jumping straight to 'HTML loads' without mentioning DNS resolution or TCP handshakes",
                            "Forgetting that HTTPS requires a TLS/SSL handshake",
                            "Mumbling buzzwords without giving the logical sequence",
                        ],
                        "personalization_tips": "Mention Chrome DevTools Network and Performance tabs where you inspect these exact phases.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "At an architectural level, typing 'google.com' triggers an orchestrated sequence across the networking and application layers:\n\n1. HSTS & DNS Lookup: The browser checks the pre-loaded HSTS list to force HTTPS immediately. DNS resolution follows a hierarchical lookup (Browser Cache -> OS hosts -> Resolv.conf -> Anycast Recursive Resolver -> Root/TLD nameservers -> Authoritative NS), utilizing EDNS client subnet to return the topologically closest CDN Edge IP via BGP Anycast routing.\n2. TCP & TLS 1.3: A TCP connection is negotiated (SYN -> SYN-ACK -> ACK). Over TLS 1.3, key exchange happens via Elliptic Curve Diffie-Hellman in a single round trip (1-RTT), verifying the X.509 certificate.\n3. HTTP/2 or HTTP/3 Multiplexing: The client opens a QUIC (UDP) or HTTP/2 stream, sending binary framed headers with HPACK compression.\n4. Edge Ingress & Reverse Proxy: Google's edge reverse proxy terminates TLS, applies DDoS mitigation, and routes the request internally via gRPC to microservices.\n5. Critical Rendering Path: As chunks arrive over TCP stream buffers, the browser engine constructs the DOM incrementally, builds the CSSOM, constructs the render tree, calculates layout geometry, and composites layers on the GPU for sub-second First Contentful Paint (FCP).",
                        "key_points": [
                            "HSTS preloading and Anycast BGP routing for CDN proximity",
                            "TLS 1.3 1-RTT key exchange and certificate verification",
                            "HTTP/2 multiplexing / HTTP/3 QUIC protocol details",
                            "Critical Rendering Path: GPU compositing and FCP optimization",
                        ],
                        "why_it_works": "Shows deep architectural mastery across OSI layers, modern protocol specs (TLS 1.3, HTTP/3), and frontend performance metrics.",
                        "common_mistakes": ["Describing old HTTP/1.0 pipelining or ignoring modern TLS 1.3 handshakes"],
                        "personalization_tips": "Reference experience optimizing Core Web Vitals (LCP, CLS, FID) in production.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I like to break this into three layers: Address Translation, Transport Security, and the Browser Rendering Engine.\nFirst, DNS converts the human host string to an IP through a tiered cache. Second, the transport layer initializes a TCP socket via SYN/ACK flags on port 443, followed immediately by TLS cryptographic negotiation using asymmetric keys to establish an ephemeral symmetric session key. Third, the client issues a GET request using HTTP framing. Upon receipt of packet streams, the browser's tokenizers convert raw bytes into HTML tokens, forming nodes on the DOM tree. Parallel CSS tokenization builds CSSOM. Combining them creates the Layout Tree, which computes exact pixel coordinates. Finally, the GPU rasterizes these layers into screen pixels.",
                        "key_points": [
                            "Three-phase breakdown: Translation, Transport Security, and Browser Engine",
                            "Asymmetric key exchange generating ephemeral symmetric session keys",
                            "Tokenization -> DOM/CSSOM -> Layout -> Rasterization",
                        ],
                        "why_it_works": "Crisp, modular explanation with accurate technical terminology.",
                        "common_mistakes": ["Confusing the DOM tree with the final Render/Layout tree"],
                        "personalization_tips": "Mention how you inspect DOM tokenization or layout thrashing in browser profilers.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "When you type 'google.com' and press Enter, five main things happen very quickly:\n1. Finding the Address: Your computer doesn't understand the word 'google.com', so it asks a phonebook called DNS to find Google's computer number (the IP address).\n2. Saying Hello (Handshake): Your browser contacts Google's server and does a quick 3-step check to make sure both computers are ready to talk.\n3. Creating a Secret Code (Security): Because of HTTPS, both computers create an encrypted lock so nobody in between can spy on what you search.\n4. Sending the Web Page: Google's server sends back the code for the web page—the HTML, styles, and scripts.\n5. Drawing on Your Screen: Your browser reads that code and draws the Google logo, search bar, and buttons on your screen. All of this happens in less than half a second!",
                        "key_points": [
                            "Simple phonebook analogy for DNS",
                            "Handshake check for connection",
                            "Encrypted security explanation",
                            "Browser drawing the page from received code",
                        ],
                        "why_it_works": "Excellently explains complex distributed systems in conversational language that anyone can follow.",
                        "common_mistakes": ["Using complicated acronyms without explaining what they actually do"],
                        "personalization_tips": "Emphasize how amazing it is that all this happens in under 300 milliseconds.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "The lifecycle of a web request exemplifies distributed systems engineering. It begins with client-side resolution where DNS maps the hostname to an optimal endpoint via Anycast routing. A secure communication channel is negotiated using modern TLS protocols to guarantee data integrity and confidentiality. Google's distributed gateway receives the transaction, applies security policies, and dispatches the request to internal services. Upon data return, the client engine processes the critical rendering path to present the interface to the end-user. Understanding this lifecycle ensures that as engineers, we can troubleshoot latency or failures at any tier—from DNS misconfigurations to frontend render bottlenecks.",
                        "key_points": [
                            "Distributed systems lifecycle perspective",
                            "End-to-end troubleshooting capability across tiers",
                        ],
                        "why_it_works": "Demonstrates holistic engineering perspective and root-cause diagnostic capability.",
                        "common_mistakes": ["Failing to mention why this knowledge matters for troubleshooting"],
                        "personalization_tips": "Mention how this helps in resolving production outages.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "This was one of the first concepts that made me fall in love with computer science. When you press Enter, your computer first looks up Google's IP address through DNS. Then it opens a secure connection using TCP and SSL. Next, Google sends back the HTML, CSS, and JavaScript. Finally, your browser parses the HTML into a DOM tree and paints the page. Learning how each layer works—from networks to browser engines—helped me write much more efficient frontend code because I understand how the browser actually renders elements.",
                        "key_points": [
                            "Expresses authentic passion for web architecture",
                            "Covers DNS, TCP/SSL, HTML/CSS transfer, and DOM painting",
                            "Connects theory to writing better frontend code",
                        ],
                        "why_it_works": "Enthusiastic, structured, and links foundational concepts to daily programming.",
                        "common_mistakes": ["Rambling without listing the 4 main stages"],
                        "personalization_tips": "Mention when you first inspected network requests in browser developer tools.",
                    },
                },
            },

            # =========================================================================
            # CRITICAL TECH 2: WHEN SHOULD YOU NEVER USE NOSQL OVER SQL?
            # =========================================================================
            {
                "text": "When would you NEVER choose a NoSQL database over a traditional relational SQL database?",
                "slug": "when-never-choose-nosql-over-relational-sql",
                "category": "critical-engineering-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("swiggy"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "You should never choose NoSQL when your system requires strict ACID transactional guarantees, financial calculations, or complex relational data. For example, if you are building a banking application, an e-commerce payment ledger, or an inventory deduction system, you cannot afford 'eventual consistency'. If a customer transfers ₹1,000 from Account A to Account B, either both balances update together or neither does. A relational SQL database (like PostgreSQL or MySQL) provides foreign key constraints, table schemas, and ACID transactions that prevent corrupted money states. In contrast, while NoSQL (like MongoDB or Cassandra) is great for high-volume logs or flexible JSON catalogs, choosing it for transactional ledger data invites silent data corruption.",
                        "key_points": [
                            "Primary red flag: Financial ledgers and banking transactions requiring strict ACID",
                            "Atomic multi-table transfers (Account A -> Account B) where partial failure is catastrophic",
                            "Data with complex relationships and foreign key integrity constraints",
                            "Danger of 'eventual consistency' in financial ledgers",
                        ],
                        "why_it_works": "Many freshers blindly chant 'NoSQL is modern and SQL is old'. Showing that you understand why SQL is indispensable for financial transactions and data integrity immediately sets you apart as a mature engineer.",
                        "common_mistakes": [
                            "Saying 'NoSQL is always better because it's faster and schema-less'",
                            "Claiming SQL cannot scale horizontally",
                            "Failing to explain what ACID transactions actually mean in real life",
                        ],
                        "personalization_tips": "Give a simple concrete example like transferring money or reserving a concert seat.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "I would strictly veto NoSQL under three architectural conditions:\n1. Strict Transactional Boundaries & Ledger Invariants: Whenever business operations require cross-entity atomicity and serializable isolation—such as accounting ledgers, stock allocations, or compliance records—relational databases with mature WAL (Write-Ahead Logging) and strict foreign keys are mandatory.\n2. Highly Relational, Unpredictable Access Patterns: NoSQL document and key-value stores require you to design data models around your queries (query-first modeling). If your business stakeholders frequently demand dynamic multi-dimensional reporting, cross-table aggregation, and analytical ad-hoc queries, doing multi-collection joins in application code creates an unmaintainable N+1 query nightmare.\n3. Schema Enforcement at Engine Level: In large enterprise teams, relying solely on application-level validation (e.g., Mongoose schemas) inevitably leads to data degradation over years of refactoring. PostgreSQL guarantees data integrity at the database engine level via constraints and strict types.",
                        "key_points": [
                            "Cross-entity atomicity and serializable isolation",
                            "Query-first modeling trap in NoSQL vs flexible relational joins in SQL",
                            "Engine-level constraint enforcement vs brittle application-level validation",
                        ],
                        "why_it_works": "Highlights real-world architectural scars. Explaining how application-level joins lead to N+1 performance bottlenecks proves deep production experience.",
                        "common_mistakes": ["Believing MongoDB's recent multi-document transactions make it identical to Postgres"],
                        "personalization_tips": "Cite a past experience where relational foreign keys prevented orphaned records in production.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "NoSQL is an anti-pattern when your domain model is graph-like or heavily normalized with many-to-many relationships, and where data anomalies are unacceptable. In relational systems, normalization to 3NF minimizes data redundancy and guarantees that an update to an entity (e.g., user address) is atomic and instantly visible across all joins. In document stores, you either duplicate data (causing update anomalies when one document fails to sync) or perform client-side joins (introducing high network latency and memory overhead). Furthermore, SQL query optimizers leverage statistical histograms, B-Trees, and Hash Joins to execute complex relational queries far more efficiently than distributed NoSQL scans.",
                        "key_points": [
                            "3NF Normalization vs Document Duplication & Update Anomalies",
                            "Client-side joins vs SQL Query Optimizer execution plans (Hash Join, Merge Join)",
                            "Guaranteed absence of orphaned records",
                        ],
                        "why_it_works": "Demonstrates deep database theory: normalization, update anomalies, and query optimizer mechanics.",
                        "common_mistakes": ["Ignoring the computational cost of client-side document joins"],
                        "personalization_tips": "Mention tools like EXPLAIN ANALYZE in PostgreSQL.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "You should never use NoSQL when money or exact numbers are involved, like in a bank or shopping cart payment. In SQL databases, if you make a transfer, the database guarantees that money cannot disappear halfway through. Also, SQL is like a well-organized Excel file where tables are linked together: if you change a user's phone number once, it updates everywhere. In NoSQL, data is often copied in multiple places, so if your code misses one spot, you get wrong or mismatched information. For anything where accuracy is 100% required, SQL is always the safer choice.",
                        "key_points": [
                            "Simple money and shopping cart analogy",
                            "Linked tables prevent mismatched information",
                            "SQL guarantees accuracy where mistakes cannot be tolerated",
                        ],
                        "why_it_works": "Crystal clear, relatable, and gets straight to the point without confusing the listener.",
                        "common_mistakes": ["Using database terms without explaining what happens when data gets corrupted"],
                        "personalization_tips": "Use the analogy of a bank passbook.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Database selection is fundamentally a risk-management decision. When organizational data governance requires strict compliance, auditability, and zero tolerance for data anomalies, relational SQL remains the industry standard. Regulated industries—banking, fintech, healthcare—mandate verifiable data integrity that relational database engines have proven over decades. While NoSQL offers excellent write-throughput for high-volume unstructured streams, deploying it where relational integrity is required introduces unacceptable operational risk and extensive custom validation overhead.",
                        "key_points": [
                            "Risk management and data governance perspective",
                            "Regulatory compliance in fintech and healthcare",
                            "Operational risk of custom application validation",
                        ],
                        "why_it_works": "Appeals strongly to tech leads, engineering managers, and corporate architects.",
                        "common_mistakes": ["Treating database choices as just a trend or fashion"],
                        "personalization_tips": "Mention data compliance frameworks like GDPR or PCI-DSS.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "When I first learned web development, I used MongoDB for everything because it seemed easy to set up without schemas. But during our college placement portal project, we had tables for Students, Companies, and Job Applications. When we tried to handle application deadlines and status updates, we ran into inconsistent data because there were no foreign key rules. We migrated the project to PostgreSQL, and having foreign keys and transactions made the whole backend cleaner and bug-free. That taught me that for structured, relational data, SQL is far superior.",
                        "key_points": [
                            "Shares a genuine learning mistake (using MongoDB blindly, then learning why SQL was needed)",
                            "Real project example: Student-Company-Application relationships",
                            "Appreciates foreign keys and transactional integrity",
                        ],
                        "why_it_works": "Incredible answer for an intern or fresher: shows self-awareness, learning from mistakes, and practical maturity.",
                        "common_mistakes": ["Pretending you knew everything from day one"],
                        "personalization_tips": "Mention your own transition from introductory tutorial databases to production PostgreSQL.",
                    },
                },
            },

            # =========================================================================
            # CRITICAL TECH 3: RACE CONDITIONS AND DEADLOCKS (ANALOGIES)
            # =========================================================================
            {
                "text": "How do you explain race conditions and deadlocks to a non-technical stakeholder or junior developer using real-world analogies?",
                "slug": "explain-race-conditions-and-deadlocks-analogies",
                "category": "critical-engineering-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("zoho"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "I like to explain them using everyday real-world situations:\n\n1. Race Condition Analogy (The Last Movie Ticket):\nImagine there is only 1 seat left for a movie. Two people at two different ticket counters click 'Book Now' at the exact same millisecond. If the software is buggy, both counters read '1 seat available', both charge the customers' credit cards, and both issue tickets for Seat 12. That is a race condition: the outcome depended on the unpredictable timing or 'race' between two processes reading and writing shared data without proper locking.\n\n2. Deadlock Analogy (The One-Lane Bridge):\nImagine two cars driving toward each other on a narrow, one-lane mountain bridge where only one car fits. They meet in the middle. Car A cannot move forward because Car B is blocking the way. Car B cannot move forward because Car A is blocking the way. Neither driver is willing to put their car in reverse. Both cars are permanently stuck, waiting for the other to move. That is a deadlock: two processes hold resources the other needs, and neither can proceed until the other releases its lock.",
                        "key_points": [
                            "Race Condition: The last movie ticket / ATM withdrawal analogy",
                            "Core mechanism: Timing conflict on shared un-locked state",
                            "Deadlock: Two cars meeting on a one-lane bridge",
                            "Core mechanism: Mutual resource locking and circular dependency",
                        ],
                        "why_it_works": "Interviewers frequently ask this to test your communication skills and conceptual clarity. Using vivid, unmistakable analogies proves you truly understand concurrent programming instead of just reciting textbook definitions.",
                        "common_mistakes": [
                            "Using technical jargon like 'mutex', 'semaphore', and 'context switch' when the question asked for non-technical analogies",
                            "Confusing race conditions with deadlocks",
                            "Giving overly complicated analogies that confuse the interviewer",
                        ],
                        "personalization_tips": "Mention the ATM cash withdrawal analogy (two people withdrawing money from the same joint account simultaneously).",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "I anchor both concepts around shared resource contention and lock management:\nFor a Race Condition, I use the 'Shared Bank Account' analogy: A husband and wife both withdraw ₹5,000 from an account with exactly ₹5,000 at two different ATMs at 12:00:00.000. Both ATMs query balance = ₹5,000. Both approve cash. The account drops to -₹5,000. In engineering, we resolve this via atomic transactions and pessimistic or optimistic locking (SELECT FOR UPDATE or version checks).\nFor a Deadlock, I use the 'Two-Key Vault' analogy: Employee A has Key 1 and needs Key 2 to open the vault. Employee B has Key 2 and needs Key 1. Employee A says 'Give me Key 2 first', while Employee B says 'Give me Key 1 first'. Neither yields. To prevent deadlocks in distributed systems, we enforce strict global lock acquisition ordering, lock acquisition timeouts, and deadlock detection algorithms.",
                        "key_points": [
                            "Race condition: Shared joint account ATM withdrawal",
                            "Technical remedies: Pessimistic/Optimistic locking, atomic operations",
                            "Deadlock: Two-key security vault and circular wait",
                            "Technical remedies: Global lock ordering hierarchy and timeouts",
                        ],
                        "why_it_works": "Combines crystal-clear intuitive analogies with the exact engineering remedies used in production.",
                        "common_mistakes": ["Failing to explain how to prevent both bugs in software"],
                        "personalization_tips": "Mention how you handled transaction locks in SQL or Redis distributed locks.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Technically, a race condition occurs when concurrent threads execute non-atomic read-modify-write sequences on shared memory, leading to data inconsistency determined by non-deterministic OS thread scheduling. The analogy is two editors editing the same Google Doc offline and overwriting each other's paragraphs upon saving. We solve it using synchronized critical sections, atomic primitives (like CAS—Compare-And-Swap), or transactional memory.\nA deadlock requires Coffman's four conditions: Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait. The classic analogy is the Dining Philosophers: five philosophers with five chopsticks needing two to eat; each picks up their left chopstick simultaneously, causing complete starvation. We eliminate deadlocks by breaking circular wait—enforcing a strict global resource acquisition hierarchy or utilizing lock-free data structures.",
                        "key_points": [
                            "Read-Modify-Write non-atomic sequence on shared state",
                            "Compare-And-Swap (CAS) and critical sections",
                            "Coffman's four conditions and Dining Philosophers analogy",
                            "Breaking circular wait via global lock ordering",
                        ],
                        "why_it_works": "Shows complete mastery of operating systems fundamentals and concurrency theory.",
                        "common_mistakes": ["Listing Coffman's conditions without explaining what they mean"],
                        "personalization_tips": "Mention multithreading experience in Java, Go goroutines, or Python asyncio.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "Here is the simplest way to understand both:\nA Race Condition is like two people reaching for the last piece of pizza at the exact same second. If they don't look at each other, both grab it and the pizza gets torn in half. In computer code, when two actions try to change the same data at the same time without waiting their turn, the data gets ruined.\nA Deadlock is like two stubborn people standing in a very narrow doorway. Person A says: 'I will only move if you move back first.' Person B says: 'I will only move if you move back first.' Neither moves, and both stand there forever stuck. In computer code, two programs are waiting for each other to finish, so the whole computer freezes.",
                        "key_points": [
                            "Race condition: Grabbing the last piece of pizza simultaneously",
                            "Deadlock: Two stubborn people blocking a narrow doorway",
                            "Zero confusing jargon",
                        ],
                        "why_it_works": "Anyone, from a non-technical HR interviewer to a fresh student, will instantly grasp the concept.",
                        "common_mistakes": ["Using technical words like 'threads' or 'semaphores' in a simple English response"],
                        "personalization_tips": "Speak naturally with hand gestures to illustrate the doorway standoff.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Clear communication of technical risks to business stakeholders is a critical engineering skill. When explaining why system concurrency safeguards are necessary, I illustrate a race condition as an inventory over-allocation risk—two customers purchasing the identical final warehouse item simultaneously due to unsynchronized state updates, leading to customer dissatisfaction. I describe deadlock as a cross-departmental dependency freeze—Finance waiting for Legal approval while Legal waits for Finance sign-off, halting operations indefinitely. Framing concurrency defects around operational risk and revenue loss helps business partners appreciate why investing in robust architecture and testing is essential.",
                        "key_points": [
                            "Translates technical defects into business risk (revenue loss, customer dissatisfaction)",
                            "Cross-departmental dependency gridlock analogy",
                        ],
                        "why_it_works": "Shows executive communication ability. Demonstrates that you can bridge the gap between engineering and business leadership.",
                        "common_mistakes": ["Getting lost in technical minutiae when talking to business leaders"],
                        "personalization_tips": "Mention how you present technical risks during sprint reviews.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "I first learned about race conditions when building my first multi-user chat app. When two users sent messages at the exact same time, the message order got completely scrambled. My mentor explained it using the movie ticket counter analogy: two people buying the last seat at the same millisecond. For deadlocks, he used the one-lane bridge analogy where neither car can move. Those two pictures made the concepts so clear to me that whenever I write asynchronous code today, I always check: 'Could two users trigger this at the same time?' and 'Could these processes get stuck waiting for each other?'",
                        "key_points": [
                            "Personal story of seeing scrambled messages in a chat app",
                            "Clear grasp of movie ticket and one-lane bridge analogies",
                            "Demonstrates that the mental model informs everyday coding habits",
                        ],
                        "why_it_works": "Honest, enthusiastic, and demonstrates how mentorship shaped your engineering discipline.",
                        "common_mistakes": ["Saying you never write bugs"],
                        "personalization_tips": "Mention your own experience building an interactive app or game.",
                    },
                },
            },
        ]

        total_questions = 0
        total_answers = 0

        for q_data in questions_data:
            cat = cats[q_data["category"]]
            role = q_data.get("role")
            comp = q_data.get("company")

            question, created = Question.objects.update_or_create(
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
            total_questions += 1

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
                total_answers += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded {total_questions} verified genuine questions with {total_answers} realistic human-like answer versions!"
            )
        )
