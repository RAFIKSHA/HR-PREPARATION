"""
Seed command for Milestone 75 Part 3 (Questions 61 to 75).
Completes the 75-question milestone with short, crisp, bullet-pointed answers in simple English.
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
    help = "Seed Questions 61 to 75 in crisp bullet points to hit 75 questions."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Seeding Milestone 75 Part 3 (Questions 61 to 75)..."))

        cats = {c.slug: c for c in Category.objects.all()}
        roles = {r.slug: r for r in Role.objects.all()}
        comps = {c.slug: c for c in Company.objects.all()}

        def make_crisp_answers(fresher_b, exp_b, tech_b, simple_b, prof_b, intern_b, key_pts, why_works, mistakes, tip, star=None):
            ans = {
                AnswerProfile.FRESHER: {"sample_response": fresher_b, "key_points": key_pts, "why_it_works": why_works, "common_mistakes": mistakes, "personalization_tips": tip},
                AnswerProfile.EXPERIENCED: {"sample_response": exp_b, "key_points": key_pts, "why_it_works": why_works, "common_mistakes": mistakes, "personalization_tips": tip},
                AnswerProfile.TECHNICAL: {"sample_response": tech_b, "key_points": key_pts, "why_it_works": why_works, "common_mistakes": mistakes, "personalization_tips": tip},
                AnswerProfile.SIMPLE: {"sample_response": simple_b, "key_points": key_pts, "why_it_works": why_works, "common_mistakes": mistakes, "personalization_tips": tip},
                AnswerProfile.PROFESSIONAL: {"sample_response": prof_b, "key_points": key_pts, "why_it_works": why_works, "common_mistakes": mistakes, "personalization_tips": tip},
                AnswerProfile.INTERNSHIP: {"sample_response": intern_b, "key_points": key_pts, "why_it_works": why_works, "common_mistakes": mistakes, "personalization_tips": tip},
            }
            if star:
                for p in ans.values():
                    p["situation"] = star["s"]
                    p["task"] = star["t"]
                    p["action"] = star["a"]
                    p["result"] = star["r"]
            return ans

        questions_data = [
            # 61. PROUDEST NON-ACADEMIC ACCOMPLISHMENT
            {
                "text": "What is your proudest non-academic accomplishment or achievement so far?",
                "slug": "proudest-non-academic-accomplishment",
                "category": "personal-background",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "My proudest achievement was leading our college's annual blood donation drive:\n"
                        "• Challenge: Past drives struggled with low turnout due to fear of needles.\n"
                        "• My action: Coordinated with doctors, ran an awareness campaign on WhatsApp, and personally donated first.\n"
                        "• Result: We collected 250+ units of blood, breaking our college's 5-year record."
                    ),
                    exp_b=(
                        "Outside work, I established a weekend tech mentoring initiative for rural school students:\n"
                        "• Purpose: Taught basic computer literacy and scratch programming to 40+ students.\n"
                        "• Leadership: Recruited 5 fellow engineers to volunteer on alternating weekends.\n"
                        "• Outcome: Two students went on to pursue computer science diplomas."
                    ),
                    tech_b=(
                        "Building and running a self-hosted Linux home server for our residential society:\n"
                        "• Setup: Converted an old refurbished laptop into a local DNS, media, and backup server.\n"
                        "• Technical lessons: Learned hardware recovery, dynamic DNS routing, and automated backups.\n"
                        "• Pride: Solving real networking problems with zero subscription costs."
                    ),
                    simple_b=(
                        "My proudest achievement was learning classical guitar and performing at a local community event:\n"
                        "• Daily practice: Practiced 45 minutes every evening for 8 months.\n"
                        "• Overcoming fear: Was terrified of stage fright, but performed two full songs successfully.\n"
                        "• Lesson: It taught me that regular practice beats natural talent every time."
                    ),
                    prof_b=(
                        "Leading a cross-functional disaster relief logistics team during regional flooding:\n"
                        "• Mobilization: Coordinated supply inventory and distribution with local authorities.\n"
                        "• Execution: Ensured rations reached 150 stranded families within 48 hours.\n"
                        "• Value: Developed high crisis leadership and stakeholder coordination under pressure."
                    ),
                    intern_b=(
                        "Captaining our college football team to the district semifinals:\n"
                        "• Teamwork: We had no professional coach, so we held daily 6 AM practice sessions.\n"
                        "• Communication: Taught me how to keep team morale high even when losing.\n"
                        "• Takeaway: It built the team-first habit I bring into software engineering."
                    ),
                    key_pts=["Real personal initiative", "Overcoming challenges through discipline", "Transferable teamwork and perseverance"],
                    why_works="Shows character, emotional depth, and leadership outside exam marks.",
                    mistakes=["Sharing political or controversial achievements", "Saying 'I don't have any'"],
                    tip="Choose an activity that required consistency over at least 3 months."
                ),
            },

            # 62. PEER PRESSURE TO CUT CORNERS / SKIP MEETINGS
            {
                "text": "How do you handle peer pressure when teammates want to cut corners or skip sprint meetings?",
                "slug": "peer-pressure-cutting-corners-skipping-meetings",
                "category": "situational-judgment",
                "role": None,
                "company": comps.get("tcs"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I stand firm on quality and professionalism without being aggressive:\n"
                        "• Lead by example: I attend meetings prepared and finish my tasks with proper testing.\n"
                        "• Gentle reminder: 'If we skip standup or tests, bugs will blow up on demo day and we will get blamed.'\n"
                        "• Professional integrity: Doing things right today saves long nights of panic tomorrow."
                    ),
                    exp_b=(
                        "I manage peer friction through team norms and collective accountability:\n"
                        "• Retrospective alignment: Address corner-cutting during sprint retrospectives as a team hygiene discussion.\n"
                        "• Automated gates: Rely on CI/CD linters and coverage checks so quality isn't an interpersonal argument.\n"
                        "• Culture champion: High-performing teams hold each other to high standards with respect."
                    ),
                    tech_b=(
                        "I use automation to enforce standards so human peer pressure becomes irrelevant:\n"
                        "• Automated PR checks: CI blocks merging if tests fail or code coverage drops.\n"
                        "• Branch protection: Nobody can push directly to main without peer reviews.\n"
                        "• Result: Systems enforce discipline, removing personal friction between engineers."
                    ),
                    simple_b=(
                        "I never join in cutting corners just because friends are doing it:\n"
                        "• Do my work honestly: I attend meetings and test my code properly.\n"
                        "• Speak up politely: Remind friends that sloppy work will embarrass the whole team later.\n"
                        "• Stay focused: My reputation for doing reliable work is my top priority."
                    ),
                    prof_b=(
                        "Adherence to organizational governance is non-negotiable:\n"
                        "• Institutional alignment: Standups and quality gates are vital communication links with leadership.\n"
                        "• Constructive influence: Emphasize the reputational liability of non-compliance on team evaluations.\n"
                        "• Professional detachment: Maintain ethical standards regardless of informal peer pressure."
                    ),
                    intern_b=(
                        "As an intern, I follow the team rules strictly:\n"
                        "• Never skip: Always join standups on time with my notes ready.\n"
                        "• Respect the process: The rules exist so senior engineers know how to unblock us.\n"
                        "• Positive peer influence: Encourage fellow interns to take our tasks seriously."
                    ),
                    key_pts=["Lead by example", "Automated CI checks remove interpersonal arguments", "Protects team reputation"],
                    why_works="Shows moral courage and reliability. Companies want people who maintain standards even when no one is watching.",
                    mistakes=["Giving in to peer pressure to look 'cool'", "Yelling or fighting with peers publicly"],
                    tip="Mention how automated tests (CI) protect the team from sloppy mistakes."
                ),
            },

            # 63. PITCHING AN IDEA AND PERSUADING TEAM
            {
                "text": "Tell me about a time you had to pitch an idea to your team and persuade them to adopt it.",
                "slug": "pitching-and-persuading-team-to-adopt-idea",
                "category": "behavioral-teamwork",
                "role": roles.get("frontend-developer"),
                "company": comps.get("swiggy"),
                "is_star_method": True,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "During our college project, my team was styling everything with plain vanilla CSS, causing class name clashes:\n"
                        "• Pitched Tailwind CSS: I showed how utility classes prevent naming conflicts and speed up styling.\n"
                        "• Built a 10-minute demo: I re-styled our navbar in Tailwind live on screen to prove how fast it was.\n"
                        "• Result: The team adopted Tailwind immediately, and we finished our frontend 3 days early."
                    ),
                    exp_b=(
                        "I persuaded our engineering team to adopt TypeScript for our legacy React frontend:\n"
                        "• Data-backed pitch: Showed that 30% of our production bugs were undefined property errors in JS.\n"
                        "• Incremental path: Proposed a zero-friction incremental adoption starting with new components only.\n"
                        "• Impact: Type-related production errors dropped to zero within three months."
                    ),
                    tech_b=(
                        "Pitched migrating from REST to GraphQL for our mobile API endpoints:\n"
                        "• Illustrated over-fetching: Showed mobile clients downloading 400KB of unused payload per screen.\n"
                        "• Proof of concept: Built a small Apollo GraphQL prototype reducing payload size by 75%.\n"
                        "• Adoption: Led team migration with widespread performance praise from mobile leads."
                    ),
                    simple_b=(
                        "In college, my teammates were manually testing forms by clicking 20 times every day:\n"
                        "• Suggested automation: I showed them a simple script that fills the form in 1 second.\n"
                        "• Showed, didn't argue: I ran the demo on my laptop so they could see the time saved.\n"
                        "• Result: Everyone loved it and we used it for the rest of the project."
                    ),
                    prof_b=(
                        "Advocated for adopting bi-weekly agile sprint retrospectives:\n"
                        "• Highlighted pain point: Recurring delivery friction was unaddressed between sprints.\n"
                        "• Structured framework: Introduced a lightweight 'What Went Well / Action Items' format.\n"
                        "• Outcome: Sprint predictability improved by 25% over two quarters."
                    ),
                    intern_b=(
                        "I suggested adding Prettier and ESLint automated formatting to our intern project repo:\n"
                        "• Problem: Teammates argued over tabs vs spaces during pull request reviews.\n"
                        "• Solution: Set up automated formatting on commit so PRs only focused on logic.\n"
                        "• Result: Our code reviews became twice as fast and completely friendly."
                    ),
                    key_pts=["Build a quick demo instead of just talking", "Show data and time saved", "Make adoption low-friction"],
                    why_works="Shows initiative, persuasive communication, and building consensus through working prototypes.",
                    mistakes=["Forcing your idea down teammates' throats", "Claiming your idea was perfect and others were stupid"],
                    tip="Always mention showing a 10-minute demo or prototype to persuade people.",
                    star={
                        "s": "Frontend styling was breaking due to CSS class name collisions across 4 developers.",
                        "t": "Persuade the team to adopt Tailwind CSS without slowing down active sprint work.",
                        "a": "Built a 10-minute live demo re-styling the navbar; showed zero class conflicts.",
                        "r": "Team voted to adopt it; completed frontend 3 days ahead of schedule."
                    }
                ),
            },

            # 64. JOINING TIMELINE & NOTICE PERIOD COMMITMENTS
            {
                "text": "If offered, how soon can you join us, and what are your commitments during your current notice period / college semester?",
                "slug": "joining-timeline-and-notice-period-commitments",
                "category": "work-ethic-relocation",
                "role": None,
                "company": comps.get("tcs"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I can join immediately upon completion of my final semester exams:\n"
                        "• Academic timeline: My final exams conclude on June 15th, and all campus paperwork will be clear.\n"
                        "• Ready to relocate: I am ready to join and relocate to any office location from July 1st onwards.\n"
                        "• Interim plan: During the gap, I will complete any onboarding prerequisites and self-study your tech stack."
                    ),
                    exp_b=(
                        "I have a standard 60-day notice period, which I will honor with complete professional integrity:\n"
                        "• Knowledge transfer: I will document all active systems and train my successor to ensure zero delivery disruption.\n"
                        "• Buyout possibility: I will explore early buyout options with HR if mutually agreeable.\n"
                        "• Definite joining date: I will keep your recruiter updated weekly throughout the notice period."
                    ),
                    tech_b=(
                        "My transition is focused on clean architectural handover:\n"
                        "• Runbooks and documentation: Finalizing architecture decision records (ADRs) and pipeline runbooks.\n"
                        "• Handover sprints: Pairing with junior developers on pending pull requests.\n"
                        "• Ready for day one: Prepared to hit the ground running on your backend repositories on my joining date."
                    ),
                    simple_b=(
                        "I am ready to join as soon as my college exams finish:\n"
                        "• Exam date: My last exam is in June.\n"
                        "• Availability: I can start working from July 1st.\n"
                        "• Flexible: I am very excited and ready to relocate to whatever city you need me in."
                    ),
                    prof_b=(
                        "I will execute an orderly transition aligned with contractual governance:\n"
                        "• Fulfill obligations: Complete all handover duties to ensure business continuity at my current firm.\n"
                        "• Transparent communication: Provide regular onboarding status updates to your talent acquisition team.\n"
                        "• Punctual start: Report on the agreed effective start date fully prepared for operational integration."
                    ),
                    intern_b=(
                        "I am available to join immediately as per your internship start schedule:\n"
                        "• College NOC: I have already obtained the No Objection Certificate (NOC) from my department HOD.\n"
                        "• Full-time dedication: My classes are completed, so I can dedicate 100% of my time to the internship.\n"
                        "• Excited to start: Ready to begin from next Monday."
                    ),
                    key_pts=["Clear, specific joining date", "Honoring commitments with professional handover", "Ready to relocate without hesitation"],
                    why_works="Shows professionalism and dependability. Never promising to walk out on an employer overnight proves you won't do that to the new company either.",
                    mistakes=["Saying 'I will ghost my current company and join tomorrow'", "Being vague about dates"],
                    tip="State your exact available date with confidence."
                ),
            },

            # 65. PUZZLE: 1000 WINE BOTTLES & 10 MICE (BINARY)
            {
                "text": "Puzzle: You have 1,000 wine bottles. Exactly ONE bottle is poisoned. The poison takes effect in exactly 24 hours. You have 10 mice and 24 hours to find the poisoned bottle. How do you find the exact poisoned bottle in a single 24-hour test?",
                "slug": "puzzle-1000-wine-bottles-10-mice-binary",
                "category": "puzzles-analytical-riddles",
                "role": None,
                "company": comps.get("infosys"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "The solution uses binary numbers (base 2):\n"
                        "• Number of states: 10 mice can form $2^{10} = 1,024$ unique states (each mouse can be Dead=1 or Alive=0).\n"
                        "• Label bottles in binary: Number bottles from 1 to 1,000 in 10-bit binary (e.g., Bottle 5 is `0000000101`).\n"
                        "• Feeding rule: Mouse $i$ drinks a drop from every bottle whose binary label has a 1 in position $i$.\n"
                        "• The decode: After 24 hours, line up the mice. If mice 1, 3, and 7 die, the poisoned bottle is binary `0001000101` (Bottle 69)! One test solves it 100%."
                    ),
                    exp_b=(
                        "This is an information-theoretic parity check:\n"
                        "• Capacity check: 1,000 candidate targets require $\\lceil \\log_2 1000 \\rceil = 10$ bits of entropy.\n"
                        "• Orthogonal bitmasking: Each mouse acts as a parity bit detector for one column of the $1000 \\times 10$ binary matrix.\n"
                        "• Zero round-trip delay: Because the test duration equals the latency window (24h), all queries must be pipelined in parallel.\n"
                        "• Result: The survival bitvector uniquely decodes the scalar index in 1 round."
                    ),
                    tech_b=(
                        "Algorithmic bitwise mapping:\n"
                        "• Map each bottle $k \\in [1, 1000]$ to its 10-bit integer representation.\n"
                        "• For each mouse $j \\in [0, 9]$: feed drop from bottle $k$ if `(k & (1 << j)) != 0`.\n"
                        "• At $T=24$: reconstructed poisoned index = $\\sum_{j=0}^{9} (\\text{is\\_dead}[j] \\ll j)$.\n"
                        "• Complexity: $O(N)$ preparation, $O(1)$ lookup time."
                    ),
                    simple_b=(
                        "Here is the simple trick using computer bits (1 and 0):\n"
                        "• Write numbers 1 to 1,000 in binary codes using 10 digits of 1s and 0s.\n"
                        "• Each mouse represents one digit in that code.\n"
                        "• If a bottle has a '1' in digit 3, mouse 3 drinks a drop.\n"
                        "• After 24 hours, the dead mice give you the 1s, and living mice give you 0s. Reading that code tells you the exact bottle!"
                    ),
                    prof_b=(
                        "The solution utilizes binary encoding to maximize channel capacity under single-iteration latency constraints:\n"
                        "• Channel capacity: 10 binary sensors yield 1,024 distinct diagnostic configurations.\n"
                        "• Parallelized matrix: Bottles are mapped to a 10-dimensional binary matrix.\n"
                        "• Single-cycle resolution: Definitively isolates the defect within the single SLA window."
                    ),
                    intern_b=(
                        "This was my favorite computer science puzzle in our digital logic class:\n"
                        "• Realizing $2^{10} = 1024 > 1000$ was the clue!\n"
                        "• Instead of testing bottles one by one, you use the mice as binary digits.\n"
                        "• Reading which mice die gives you the binary number of the poisoned bottle. It made me appreciate binary math in real life."
                    ),
                    key_pts=["10 mice = 2^10 = 1,024 combinations", "Label bottles in 10-bit binary (1 to 1000)", "Mice mortality bitvector directly decodes the bottle"],
                    why_works="Iconic placement puzzle (Infosys, TCS Digital, Amazon). Connects computer science binary representation to physical problem solving.",
                    mistakes=["Trying to test bottles sequentially (takes 1,000 days)", "Forgetting that 2^10 is 1,024"],
                    tip="Write 2^10 = 1024 on paper to show your immediate intuition."
                ),
            },

            # 66. WHAT IS AN API EXPLAINED SIMPLY
            {
                "text": "What is an API, and how do you explain it to a 10-year-old or non-technical person?",
                "slug": "what-is-an-api-explained-simply",
                "category": "critical-engineering-judgment",
                "role": roles.get("full-stack-engineer"),
                "company": comps.get("zoho"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I use the 'Restaurant Waiter' analogy:\n"
                        "• You (The Client): You sit at a table looking at a menu of items you can order.\n"
                        "• The Kitchen (The Server/Database): Cooks prepare the food, but you are not allowed to walk into the kitchen to grab ingredients.\n"
                        "• The Waiter (The API): Takes your order, delivers it to the kitchen, and brings back your food safely.\n"
                        "• In software: An API is the messenger that lets two different computer programs talk to each other safely."
                    ),
                    exp_b=(
                        "An API (Application Programming Interface) is a contractual boundary between systems:\n"
                        "• Encapsulation: Hides underlying database schemas and business logic behind clean endpoints.\n"
                        "• Standardized protocol: Uses HTTP/JSON, gRPC, or GraphQL to allow heterogeneous clients (mobile, web, third-parties) to interact uniformly.\n"
                        "• System stability: Enforces rate-limiting, authentication, and schema validation to protect core systems."
                    ),
                    tech_b=(
                        "Technically, an API defines a formal interface contract:\n"
                        "• Transport & Format: Typically REST over HTTP/HTTPS carrying serialized JSON payloads with standardized HTTP status codes (200, 400, 500).\n"
                        "• Idempotency & Methods: GET for safe retrieval, POST for creation, PUT/PATCH for updates, DELETE for removal.\n"
                        "• Decoupling: Allows frontend client apps and backend databases to deploy and scale independently."
                    ),
                    simple_b=(
                        "An API is like an electrical wall socket in your room:\n"
                        "• The socket (API): You plug in your laptop, mobile charger, or TV.\n"
                        "• The power plant (Server): Generates electricity miles away.\n"
                        "• Why it helps: You don't need to know how the power plant works—you just plug into the socket and get electricity safely!"
                    ),
                    prof_b=(
                        "APIs serve as the foundational digital currency of modern enterprise architecture:\n"
                        "• Business enablement: Allows organizations to monetize core data assets and integrate with external partners (e.g., Stripe, Google Maps).\n"
                        "• Governance: Provides a unified gateway for access control, audit logging, and SLA enforcement.\n"
                        "• Value: Turns internal IT capabilities into reusable, composable business services."
                    ),
                    intern_b=(
                        "When I first learned coding, I thought apps had to do everything themselves:\n"
                        "• The breakthrough: Learning that Swiggy doesn't build its own maps—it uses the Google Maps API.\n"
                        "• Analogy: An API is like ordering food on Swiggy—you choose what you want, Swiggy fetches it from the restaurant, and brings it to your doorstep.\n"
                        "• In code: It lets developers build amazing apps faster by connecting existing tools together."
                    ),
                    key_pts=["Restaurant waiter analogy", "Wall socket analogy", "Lets two different programs communicate safely"],
                    why_works="Simple, vivid, and eliminates technical jargon while remaining 100% accurate.",
                    mistakes=["Listing technical acronyms like SOAP, REST, and RPC without explaining what it actually does"],
                    tip="The restaurant waiter analogy is universally loved by HR and managerial panels."
                ),
            },

            # 67. MANAGING ENERGY & AVOIDING BURNOUT DURING CRUNCH WEEKS
            {
                "text": "How do you manage your energy and avoid burnout during high-pressure crunch weeks?",
                "slug": "managing-energy-and-avoiding-burnout-crunch-weeks",
                "category": "work-ethic-relocation",
                "role": None,
                "company": comps.get("swiggy"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I treat energy management like marathon running, not a 100-meter sprint:\n"
                        "• Prioritize top 3 tasks: Every morning, I pick the three most critical tickets and focus on them first.\n"
                        "• Mandatory breaks: Use 5-minute walking breaks every 90 minutes to prevent mental fatigue.\n"
                        "• Non-negotiables: 7 hours of sleep and regular water—skipping sleep leads to careless bugs that take twice as long to fix."
                    ),
                    exp_b=(
                        "I protect engineering sustainable pace through structured boundaries:\n"
                        "• Triage mercilessly: Push non-critical meetings and cosmetic tickets out of the release path.\n"
                        "• Protect focus blocks: Turn off non-urgent Slack notifications during deep coding windows.\n"
                        "• Post-crunch recovery: Schedule deliberate recovery time and backlog tech-debt retrospectives after launch."
                    ),
                    tech_b=(
                        "I use automation to reduce cognitive fatigue:\n"
                        "• Automated CI pipelines: Let automated tests catch regressions so I don't waste energy on manual testing.\n"
                        "• Checklist-driven deployments: Use written runbooks so tired late-night brains don't miss critical commands.\n"
                        "• Sustainable velocity: High code quality during crunch weeks prevents weekend emergency hotfixes."
                    ),
                    simple_b=(
                        "When there is heavy pressure, staying calm is my biggest superpower:\n"
                        "• One task at a time: I don't stress about 10 tasks at once; I finish task #1 first.\n"
                        "• Sleep well: I make sure to sleep properly so my brain stays sharp.\n"
                        "• Stay positive: A calm mind solves problems much faster than an exhausted, panicked mind."
                    ),
                    prof_b=(
                        "Sustainable operational capability is a professional duty:\n"
                        "• Workload scoping: Ensure delivery commitments are realistic and aligned with resource capacity.\n"
                        "• Resilience discipline: Maintain physical and cognitive equilibrium to ensure continuous decision quality.\n"
                        "• Institutional culture: Foster an environment where team members support each other without burnout."
                    ),
                    intern_b=(
                        "During our college project submission week, our team learned this the hard way:\n"
                        "• The mistake: We stayed awake for 36 hours and accidentally deleted our database table in exhaustion.\n"
                        "• The lesson: Now I always insist on regular sleep and taking short breaks.\n"
                        "• Result: We finish projects faster with zero late-night disaster bugs."
                    ),
                    key_pts=["Prioritize top 3 tickets", "7 hours of sleep keeps brain sharp (tired brains write buggy code)", "One task at a time"],
                    why_works="Shows self-awareness and sustainable maturity. Employers know burnt-out developers write buggy code and quit.",
                    mistakes=["Bragging that you sleep 2 hours a night and drink 10 energy drinks", "Claiming you never feel stress"],
                    tip="Emphasize that good rest prevents production bugs."
                ),
            },

            # 68. WORKING WITH A PERSONALITY CLASH
            {
                "text": "Describe a situation where you had to work with a teammate whose working style or personality clashed with yours.",
                "slug": "working-with-personality-clash-colleague",
                "category": "conflict-failure",
                "role": None,
                "company": comps.get("amazon-india"),
                "is_star_method": True,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "During a hackathon, I was paired with a peer who loved planning every detail for hours, while I preferred coding quick prototypes:\n"
                        "• Found the middle ground: Instead of arguing, I proposed a 30-minute timebox for planning, followed by building the first prototype.\n"
                        "• Appreciated the difference: His planning caught edge cases I missed, and my prototyping helped us submit on time.\n"
                        "• Lesson: Diversity of working styles makes a team stronger if you respect each other's strengths."
                    ),
                    exp_b=(
                        "I collaborated with a senior engineer who preferred blunt, asynchronous PR comments without pleasantries:\n"
                        "• Depersonalized communication: Recognized his bluntness was focused on code quality, not a personal attack.\n"
                        "• Adapted workflow: Provided detailed PR descriptions with benchmark telemetry matching his data-first style.\n"
                        "• Result: Built high mutual respect and shipped three high-throughput microservices together."
                    ),
                    tech_b=(
                        "Navigated a design disagreement with an engineer who preferred bleeding-edge beta libraries:\n"
                        "• Anchored on production risk: Evaluated library maintainability, CVE vulnerability history, and LTS support.\n"
                        "• Collaborative compromise: Used the stable framework for core backend and isolated the beta tool to an internal dev tool.\n"
                        "• Outcome: Satisfied their innovation drive while protecting production uptime."
                    ),
                    simple_b=(
                        "In college, a teammate liked working late at night, while I preferred working early in the morning:\n"
                        "• Respect the difference: We didn't force each other to change our schedules.\n"
                        "• Clear handover notes: I wrote clear notes before sleeping, and he reviewed them at night.\n"
                        "• Result: Our project was moving 24 hours a day and we finished ahead of time."
                    ),
                    prof_b=(
                        "Professional environments require emotional intelligence and interpersonal flexibility:\n"
                        "• Focus on shared objectives: Subordinated stylistic differences to sprint milestones and client deliverables.\n"
                        "• Established operating cadence: Agreed on explicit communication protocols and documentation standards.\n"
                        "• Professional synergy: Leveraged complementary strengths to achieve superior project outcomes."
                    ),
                    intern_b=(
                        "During my college group project, one teammate was very quiet and rarely spoke in meetings:\n"
                        "• Encouraged inclusion: Instead of ignoring him, I asked him in a 1-on-1: 'What do you think about this database design?'\n"
                        "• Found his strength: He was brilliant at SQL and wrote our entire database schema.\n"
                        "• Takeaway: Taking time to understand different personalities helps everyone contribute their best."
                    ),
                    key_pts=["Focus on shared goals, not personal styles", "Find compromises (timeboxing, clear handovers)", "Diversity of styles makes teams stronger"],
                    why_works="Shows high emotional intelligence (EQ) and ability to collaborate with anyone.",
                    mistakes=["Insulting the coworker as 'difficult' or 'stubborn'", "Claiming you have never had a clash"],
                    tip="Highlight how understanding their strength helped the project succeed.",
                    star={
                        "s": "Hackathon teammate wanted to plan on paper for 6 hours; I wanted to build working prototypes immediately.",
                        "t": "Unify working styles without wasting hackathon competition hours.",
                        "a": "Agreed to a 30-minute planning timebox followed by immediate sprint prototyping.",
                        "r": "Merged planning rigor with fast execution; won 2nd place in the hackathon."
                    }
                ),
            },

            # 69. SECURITY FLAW RIGHT BEFORE PUBLIC DEMO
            {
                "text": "What would you do if you notice a serious security vulnerability in your code right before a public demo?",
                "slug": "security-flaw-right-before-public-demo",
                "category": "situational-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("zoho"),
                "is_star_method": True,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "Security and user safety must ALWAYS come before demo vanity:\n"
                        "• Inform lead immediately: I would alert my mentor 15 minutes before the demo: 'I discovered SQL injection risk in the search bar.'\n"
                        "• Mitigate for demo: Temporarily disable the vulnerable search feature and demo the other working modules.\n"
                        "• Never hide it: Hiding a security bug is 100 times worse than demoing with one feature disabled."
                    ),
                    exp_b=(
                        "In production systems, security is an absolute release blocker:\n"
                        "• Risk containment: Instantly disable the affected endpoint via WAF rules or feature toggles.\n"
                        "• Transparent leadership sync: Inform the product director and demonstrate the remaining 95% of stable functionality.\n"
                        "• Expedited hotfix: Patch the vulnerability with parameterized queries and regression tests before public access."
                    ),
                    tech_b=(
                        "Technical vulnerability containment:\n"
                        "• Exploit mitigation: Apply an input sanitation middleware or WAF regex rule immediately.\n"
                        "• Demo scoping: If unpatchable in 10 minutes, stub the route with static mock JSON responses for the UI presentation.\n"
                        "• Root cause fix: Refactor the ORM query post-demo to use prepared statements and parameterized inputs."
                    ),
                    simple_b=(
                        "If I find a security bug, I will never pretend it isn't there:\n"
                        "• Tell my lead right away: Show them the bug honestly.\n"
                        "• Turn off that one button: Hide that feature during the presentation so nobody can hack it.\n"
                        "• Fix it properly: After the demo, spend time to write the fix safely."
                    ),
                    prof_b=(
                        "Fiduciary duty and corporate liability take precedence over marketing showcases:\n"
                        "• Risk triage: Execute immediate containment to prevent enterprise data compromise.\n"
                        "• Executive briefing: Advise executive sponsors of the adjusted demo flow with complete transparency.\n"
                        "• Institutional credibility: Protecting client data integrity is the highest hallmark of engineering professionalism."
                    ),
                    intern_b=(
                        "During our college exhibition, I realized anyone could view admin pages by changing the URL:\n"
                        "• Ran to my professor: 'Sir, our admin route lacks an authentication check.'\n"
                        "• Quick fix: We commented out the admin link and tested only the student flow during the inspection.\n"
                        "• Praise: The judge appreciated our honesty and gave us credit for catching our own bug."
                    ),
                    key_pts=["Security always overrides demo vanity", "Disable/toggle off vulnerable feature immediately", "Never hide or sweep bugs under the rug"],
                    why_works="Proves ethical integrity and engineering courage. Sweeping a bug under the rug to look good in a demo is a massive red flag.",
                    mistakes=["Saying 'I would just hope nobody notices and show it anyway'", "Blaming the person who wrote the bug"],
                    tip="Emphasize that using a feature flag to disable the feature is the professional way to proceed.",
                    star={
                        "s": "Discovered that unauthenticated users could access admin endpoints 20 minutes before a project review.",
                        "t": "Prevent unauthorized data access without canceling the entire demonstration.",
                        "a": "Alerted the team lead, disabled the admin route in middleware, and showcased the student features.",
                        "r": "Delivered a secure demo; patched the auth guard with JWT middleware that evening."
                    }
                ),
            },

            # 70. WORK ENVIRONMENT FOR PEAK PRODUCTIVITY
            {
                "text": "What kind of work environment and team culture helps you perform at your best?",
                "slug": "work-environment-for-peak-productivity",
                "category": "career-goals-fit",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I thrive in an environment built on curiosity, mentorship, and clear feedback:\n"
                        "• Psychological safety: A culture where asking thoughtful questions is welcomed rather than mocked.\n"
                        "• High standards: Teams that care about clean code, unit tests, and thorough pull request reviews.\n"
                        "• Collaborative spirit: Where teammates celebrate wins together and support each other when challenges arise."
                    ),
                    exp_b=(
                        "I perform best in an autonomous, outcome-oriented engineering culture:\n"
                        "• Ownership: Teams that give engineers autonomy over how problems are solved rather than micromanaging hours.\n"
                        "• Data-driven decisions: Where architecture is decided by telemetry and benchmarks, not seniority politics.\n"
                        "• Blameless retrospectives: Where failures are treated as systemic learning opportunities."
                    ),
                    tech_b=(
                        "I thrive where engineering craftsmanship and developer experience (DX) are prioritized:\n"
                        "• Modern tooling: Fast CI/CD pipelines, containerized local development, and thorough documentation.\n"
                        "• Deep work culture: Dedicated uninterrupted focus blocks without meeting overload.\n"
                        "• Continuous learning: Teams that read whitepapers, attend tech talks, and write clean code."
                    ),
                    simple_b=(
                        "Here is the environment where I do my best work:\n"
                        "• Friendly teammates: People who communicate politely and help each other.\n"
                        "• Clear goals: Knowing exactly what needs to be delivered each week.\n"
                        "• Good learning: A team where seniors share their knowledge patiently."
                    ),
                    prof_b=(
                        "I excel in organizations that balance strategic vision with operational excellence:\n"
                        "• Transparent governance: Open communication channels between leadership and engineering units.\n"
                        "• Meritocratic accountability: Where contributions and business impact are recognized objectively.\n"
                        "• Professional respect: A culture founded on mutual respect, diversity of thought, and institutional integrity."
                    ),
                    intern_b=(
                        "As someone starting my career, the ideal environment is one with great mentors:\n"
                        "• Patient guidance: Seniors who take 10 minutes to explain 'why' code should be written a certain way.\n"
                        "• Real responsibility: Being given real bugs and features to work on rather than dummy tasks.\n"
                        "• Positive energy: A supportive team that makes coming to work exciting every day."
                    ),
                    key_pts=["Psychological safety to ask questions", "High engineering standards and code reviews", "Collaborative, blameless culture"],
                    why_works="Shows you are self-aware, culture-conscious, and care about team quality rather than just isolated coding.",
                    mistakes=["Saying 'I like to work completely alone with nobody talking to me'", "Demanding luxurious perks"],
                    tip="Mention that clear PR reviews and constructive feedback help you grow fastest."
                ),
            },

            # 71. PUZZLE: MEASURING 4 LITERS USING 3L AND 5L JUGS
            {
                "text": "Puzzle: You have an infinite water supply and two unmarked jugs: one 3-liter jug and one 5-liter jug. How can you measure exactly 4 liters of water?",
                "slug": "puzzle-measure-4-liters-3-liter-5-liter-jugs",
                "category": "puzzles-analytical-riddles",
                "role": None,
                "company": comps.get("infosys"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "Here is the simple step-by-step solution:\n"
                        "• Step 1: Fill the 5-liter jug completely to the brim (5L in 5L jug, 0L in 3L jug).\n"
                        "• Step 2: Pour water from the 5L jug into the 3L jug until full. Exactly 2 liters remain in the 5L jug! (2L in 5L jug, 3L in 3L jug).\n"
                        "• Step 3: Empty the 3L jug onto the ground. (2L in 5L jug, 0L in 3L jug).\n"
                        "• Step 4: Pour the 2 liters from the 5L jug into the 3L jug. (0L in 5L jug, 2L in 3L jug).\n"
                        "• Step 5: Fill the 5L jug completely to the brim again! (5L in 5L jug, 2L in 3L jug).\n"
                        "• Step 6: Pour water from the 5L jug into the 3L jug until it is full (it only needs 1 liter!). Exactly 4 liters are left in the 5L jug! ($5 - 1 = 4L$)."
                    ),
                    exp_b=(
                        "This is a state-transition problem on a Diophantine equation $3x + 5y = 4$:\n"
                        "• State vector $(J_3, J_5)$ initialized at $(0, 0)$.\n"
                        "• Transitions: $(0, 5) \\to (3, 2) \\to (0, 2) \\to (2, 0) \\to (2, 5) \\to (3, 4)$.\n"
                        "• Target: The state $(3, 4)$ yields exactly 4 liters in the 5L jug in 6 operations.\n"
                        "• Dual solution: Filling 3L first reaches the target in 7 steps: $(3, 0) \\to (0, 3) \\to (3, 3) \\to (1, 5) \\to (1, 0) \\to (0, 1) \\to (3, 1) \\to (0, 4)$."
                    ),
                    tech_b=(
                        "We can model this as Breadth-First Search (BFS) on an unweighted state graph:\n"
                        "• Graph nodes: Valid tuples $(a, b)$ where $a \\in [0, 3], b \\in [0, 5]$.\n"
                        "• Operations: Fill(A), Fill(B), Empty(A), Empty(B), Pour(A->B), Pour(B->A).\n"
                        "• Shortest path to $(*, 4)$ produces the 6-step sequence via Pour(5->3).\n"
                        "• Solvability guaranteed by Bézout's identity: $\\gcd(3, 5) = 1$, which divides 4."
                    ),
                    simple_b=(
                        "Here is the easiest way to do it in 6 simple steps:\n"
                        "• Fill 5L jug. Pour into 3L jug. You have 2L left in the 5L jug.\n"
                        "• Throw away the water in the 3L jug. Move the 2L into the 3L jug.\n"
                        "• Fill the 5L jug again. Pour into the 3L jug until it fills up (it only takes 1L).\n"
                        "• You are left with exactly 4 liters in the 5L jug!"
                    ),
                    prof_b=(
                        "The puzzle resolves resource aggregation via iterative volumetric calibration:\n"
                        "• Iterative delta isolation: Isolates a 2-liter residual in Phase 1 ($5 - 3 = 2$).\n"
                        "• Capacity pre-loading: Transferring the 2-liter residual into the 3-liter vessel leaves exactly 1 liter of headroom.\n"
                        "• Final extraction: Discharging 1 liter from a full 5-liter vessel yields precisely 4 liters."
                    ),
                    intern_b=(
                        "This is the famous Die Hard water jug puzzle!\n"
                        "• Key trick: Realizing that the 3L jug with 2L inside only needs 1 more liter to be full.\n"
                        "• Final step: When you pour from a full 5L jug into that 1L space, exactly 4 liters stay behind.\n"
                        "• Takeaway: Clear step-by-step logic solves problems that look tricky at first glance."
                    ),
                    key_pts=["Fill 5L -> pour into 3L (2L left)", "Empty 3L -> move 2L to 3L", "Fill 5L -> top off 3L (takes 1L, leaves exactly 4L)"],
                    why_works="Iconic placement puzzle (Infosys, TCS Ninja, Cognizant). Explaining the 6 steps cleanly proves structured logic.",
                    mistakes=["Trying to guess half-filled jugs (the jugs are unmarked!)", "Losing track of water volumes midway"],
                    tip="Write the numbers (5,0 -> 2,3 -> 2,0 -> 0,2 -> 5,2 -> 4,3) on paper as you speak."
                ),
            },

            # 72. MICROSERVICES VS MONOLITH ARCHITECTURES
            {
                "text": "How do you explain the difference between a Monolith and Microservices architecture, and when would you choose each?",
                "slug": "microservices-vs-monolith-tradeoffs",
                "category": "critical-engineering-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("swiggy"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I use the 'Swiss Army Knife vs Toolbox' analogy:\n"
                        "• Monolith (Swiss Army Knife): Everything is in one single codebase and deployment package. Simple to develop, test, and deploy for small teams.\n"
                        "• Microservices (Dedicated Toolbox): Separate independent tools (hammer, screwdriver, pliers) that communicate over networks. Scales across 50+ developers, but adds network latency and deployment complexity.\n"
                        "• My rule: Start with a clean modular monolith! Only break into microservices when team size or scaling bottlenecks demand it."
                    ),
                    exp_b=(
                        "Architecture follows Conway's Law—it is an organizational scaling tool:\n"
                        "• Monolith: Single deployment unit with in-process function calls, shared database ACID transactions, and zero network serialization overhead. Ideal for 0-to-1 startups.\n"
                        "• Microservices: Decoupled service boundaries allowing independent scaling, independent CI/CD, and failure isolation. However, it introduces distributed transactions (Sagas), eventual consistency, and observability overhead (tracing).\n"
                        "• Decision rule: Don't do microservices for code structure; do them when 20+ teams need to deploy independently without blocking each other."
                    ),
                    tech_b=(
                        "From a distributed systems perspective:\n"
                        "• Latency & Serialization: Monoliths execute via CPU stack frames (nanoseconds). Microservices incur TCP/TLS handshakes, JSON/gRPC serialization, and network latency (milliseconds).\n"
                        "• Data Consistency: Monoliths leverage database foreign keys and two-phase commits. Microservices require event sourcing, outbox patterns, and idempotent consumer queues.\n"
                        "• Modern compromise: Modular Monoliths with strict boundary domains."
                    ),
                    simple_b=(
                        "Here is the easiest way to understand both:\n"
                        "• Monolith is like a big shopping mall: Everything (clothes, groceries, food) is under one roof. If the power fails, the whole mall closes.\n"
                        "• Microservices are like separate shops on a street: If the shoe store closes for repairs, the grocery store next door is still open.\n"
                        "• Which is better? For a small new business, one mall is cheaper and easier. When you become huge, separate shops work better."
                    ),
                    prof_b=(
                        "The choice is fundamentally a trade-off between operational complexity and organizational velocity:\n"
                        "• Cost governance: Monolithic systems minimize infrastructure overhead and monitoring licensing costs during early growth.\n"
                        "• Enterprise scale: Microservices enable parallelized sprint execution across large engineering departments with isolated blast radiuses.\n"
                        "• Strategic recommendation: Maintain architectural modularity first, migrating to distributed services only when justified by business metrics."
                    ),
                    intern_b=(
                        "When I first started, everyone on social media was hyping microservices:\n"
                        "• College project reality: We tried splitting our project into 5 microservices and spent all night fixing broken API connections and Docker networks instead of coding features.\n"
                        "• The lesson: A clean monolith is fast and simple for small teams. Don't add distributed complexity unless you really need it."
                    ),
                    key_pts=["Monolith = All in one (simple, fast in-memory calls)", "Microservices = Decoupled services (independent deploy, network overhead)", "Start with clean modular monolith; split when team size requires it"],
                    why_works="Shows engineering pragmatism. Avoids the junior mistake of blindly worshipping microservices.",
                    mistakes=["Saying 'Monoliths are obsolete and bad'", "Ignoring network latency and distributed transaction headaches"],
                    tip="Mention that modular monoliths are often the best starting choice."
                ),
            },

            # 73. HANDLING FAILURE / BIGGEST LEARNING EXPERIENCE
            {
                "text": "How do you handle failure, and what is the biggest failure you have experienced so far?",
                "slug": "handling-failure-biggest-learning-experience",
                "category": "conflict-failure",
                "role": None,
                "company": comps.get("amazon-india"),
                "is_star_method": True,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I view failure as tuition fees for wisdom—you only fail if you don't learn:\n"
                        "• The failure: During our 3rd-year hackathon, I didn't test our database connection on a live server, and our demo crashed on stage.\n"
                        "• Immediate ownership: I didn't blame the WiFi or teammates; I apologized to the team and owned the mistake.\n"
                        "• The lasting habit: I created a 10-point deployment checklist that our team has used in every hackathon since, with zero failed demos."
                    ),
                    exp_b=(
                        "In production engineering, failures are systemic feedback signals:\n"
                        "• The incident: Early in my career, I deployed an unindexed database migration that caused a 15-minute checkout outage during peak hours.\n"
                        "• Remediation: Rolled back within 4 minutes, killed the locked transactions, and conducted a transparent blameless post-mortem.\n"
                        "• Systemic fix: Implemented automated migration linters in CI that reject unindexed foreign keys automatically enterprise-wide."
                    ),
                    tech_b=(
                        "I analyze failure through root-cause analysis (5-Whys) rather than emotional panic:\n"
                        "• Architectural oversight: Miscalculated Redis cache TTL during a flash sale, causing a cache avalanche that overwhelmed our PostgreSQL primary.\n"
                        "• Technical mitigation: Implemented cache jitter (randomized TTL) and circuit breakers to prevent thundering herds.\n"
                        "• Result: Zero database saturation across subsequent sales events."
                    ),
                    simple_b=(
                        "When I make a mistake, I follow three honest steps:\n"
                        "• Admit it immediately: Don't hide or make excuses.\n"
                        "• Fix the damage: Work hard to put things right.\n"
                        "• Learn the lesson: Make sure the same mistake never happens twice."
                    ),
                    prof_b=(
                        "Institutional resilience requires embracing accountability and continuous process improvement:\n"
                        "• Project variance: Underestimated vendor API integration complexity, resulting in a three-week delivery milestone delay.\n"
                        "• Leadership governance: Communicated the variance proactively, restructured the critical path, and absorbed non-critical sprint scope.\n"
                        "• Governance outcome: Revised estimation templates to include mandatory 20% integration buffers for third-party dependencies."
                    ),
                    intern_b=(
                        "During my college lab exam, I rushed and accidentally formatted the wrong test drive:\n"
                        "• Owned up: Immediately called the lab assistant and explained what happened.\n"
                        "• Rebuilt from backups: Spent the next 3 hours recovering the student files from our backup server.\n"
                        "• Life lesson: Double-check every command before pressing Enter, especially with disk operations."
                    ),
                    key_pts=["Take full ownership without excuses", "Fix the immediate damage", "Build a checklist or automated guardrail so it never repeats"],
                    why_works="Authentic, humble, and shows continuous learning. Interviewers hate candidates who claim they have never failed.",
                    mistakes=["Saying 'I have never failed at anything'", "Blaming someone else for the failure"],
                    tip="Always share the specific concrete habit or checklist you built after the mistake."
                    ,star={
                        "s": "Failed to test database connection strings on staging before our final hackathon pitch.",
                        "t": "Present a working demo to judges without crashing.",
                        "a": "Demo crashed on stage; owned the mistake, apologized to the team, and rebuilt a pre-flight checklist.",
                        "r": "Used the checklist for every future project with zero demo failures; won 2nd place in the next hackathon."
                    }
                ),
            },

            # 74. THREE TRAITS OF GREAT ENGINEERS (NON-CODING)
            {
                "text": "What are three qualities of a great software engineer that have nothing to do with writing code?",
                "slug": "three-traits-of-great-engineers-non-coding",
                "category": "personal-background",
                "role": None,
                "company": comps.get("zoho"),
                "is_star_method": False,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "The three most important non-coding traits are:\n"
                        "• Clear communication: The ability to explain technical problems in simple words so anyone can understand.\n"
                        "• High empathy: Caring about the end user who uses your app and respecting the teammate reviewing your pull request.\n"
                        "• Dependability: Showing up on time, keeping your promises, and being someone the team can always count on."
                    ),
                    exp_b=(
                        "Beyond algorithmic syntax, great engineers excel at:\n"
                        "• Problem decomposition: Knowing what NOT to build—simplifying requirements before writing a single line of code.\n"
                        "• Ego detachment: Viewing code review as a team quality gate rather than a personal appraisal.\n"
                        "• Business acumen: Understanding how engineering decisions directly affect revenue, customer retention, and cloud costs."
                    ),
                    tech_b=(
                        "At an engineering leadership level:\n"
                        "• First-principles curiosity: Understanding how underlying hardware, networking, and operating systems work.\n"
                        "• Tenacity in debugging: Staying calm and methodical when hunting down distributed race conditions.\n"
                        "• Knowledge sharing: Writing clear documentation and mentoring juniors to multiply team output."
                    ),
                    simple_b=(
                        "To me, the three best qualities are:\n"
                        "• Honesty: Admitting when you don't know something instead of guessing.\n"
                        "• Patience: Staying calm when code breaks or when explaining things to others.\n"
                        "• Reliability: Finishing your tasks on time so the team can trust you."
                    ),
                    prof_b=(
                        "Enterprise software engineering demands:\n"
                        "• Stakeholder alignment: Translating complex technical trade-offs into actionable business decisions.\n"
                        "• Operational discipline: Strict adherence to quality standards, documentation, and compliance frameworks.\n"
                        "• Institutional stewardship: Lifting team capabilities and mentoring the next generation of engineers."
                    ),
                    intern_b=(
                        "As an intern, the qualities I admire most in my senior mentors are:\n"
                        "• Patience: Answering my questions without making me feel small.\n"
                        "• Clear explanations: Drawing architecture on a whiteboard simply.\n"
                        "• Humility: Senior engineers with 10 years of experience who still say 'Let me check the documentation.'"
                    ),
                    key_pts=["Clear communication", "Empathy & ego detachment", "Dependability & business awareness"],
                    why_works="Shows deep maturity. Coding is only 40% of an engineer's job; collaboration, communication, and empathy determine long-term success.",
                    mistakes=["Listing technical skills like 'knowing C++ or Docker'", "Sounding like an isolated lone-wolf"],
                    tip="Mention empathy for the end user and teammates."
                ),
            },

            # 75. CLIENT ASKS FOR IMPOSSIBLE OR PRIVACY-VIOLATING FEATURE
            {
                "text": "What would you do if a client or manager asks you to build a feature that is technically impossible or violates user privacy?",
                "slug": "client-asks-for-impossible-or-privacy-violating-feature",
                "category": "situational-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("amazon-india"),
                "is_star_method": True,
                "is_featured": True,
                "answers": make_crisp_answers(
                    fresher_b=(
                        "I never say an aggressive 'no', nor do I blindly build something unethical:\n"
                        "• Understand the underlying goal: Ask: 'What business problem are you trying to solve with this data?'\n"
                        "• Explain the risk clearly: 'Tracking background location without permission violates Apple/Google store policies and GDPR, risking an app ban.'\n"
                        "• Offer an ethical alternative: 'Instead, we can prompt for location only when they click 'Find Stores Near Me', which complies with privacy laws.'"
                    ),
                    exp_b=(
                        "I reframe compliance and technical barriers around business liability and viable alternatives:\n"
                        "• Regulatory risk assessment: Detail how storing plaintext customer data violates GDPR/DPDP Act, exposing the company to severe regulatory fines.\n"
                        "• Technical RFC with alternative: Propose differential privacy, zero-knowledge proofs, or anonymized tokenization.\n"
                        "• Collaborative alignment: Guide the stakeholder to a solution that achieves business insight without ethical or legal exposure."
                    ),
                    tech_b=(
                        "Technical boundary enforcement and ethical architecture:\n"
                        "• Cryptographic boundaries: If asked to bypass encryption, articulate the failure modes and security vulnerabilities.\n"
                        "• Data minimization: Apply privacy-by-design principles (e.g., k-anonymity, hashing, client-side encryption).\n"
                        "• Solution: Achieve the stakeholder's analytical requirement using anonymized aggregate metrics instead of raw PII."
                    ),
                    simple_b=(
                        "If someone asks for something that breaks privacy or company rules:\n"
                        "• Don't just say 'no': Speak politely and explain why that feature causes trouble.\n"
                        "• Explain the danger: Tell them it could get our app banned or get the company sued.\n"
                        "• Offer a safe alternative: Show a legal, safe way to get the same result."
                    ),
                    prof_b=(
                        "Professional governance and ethical integrity are paramount:\n"
                        "• Compliance consultation: Involve legal and compliance officers when feature requests touch sensitive regulatory boundaries.\n"
                        "• Risk documentation: Document enterprise liability risks in formal architectural review minutes.\n"
                        "• Strategic alternative: Partner with business stakeholders to deliver compliant, sustainable solutions."
                    ),
                    intern_b=(
                        "During a hackathon, a teammate suggested scraping protected user profiles without consent:\n"
                        "• Spoke up: 'Hey, this violates their terms of service and can get our hackathon entry disqualified.'\n"
                        "• Suggested safe route: We used the official public API with sample mock data instead.\n"
                        "• Outcome: The judges praised our compliance awareness and awarded us clean code recognition."
                    ),
                    key_pts=["Understand the business goal first", "Explain legal/app store ban risks politely", "Offer an ethical, compliant alternative"],
                    why_works="Shows consultative leadership and uncompromised ethics. You don't just say 'no', you guide stakeholders to a legal, working solution.",
                    mistakes=["Blindly building illegal or spyware features", "Arguing aggressively with clients"],
                    tip="Mention GDPR, India's DPDP Act, or Apple App Store privacy guidelines.",
                    star={
                        "s": "Client wanted to track user background GPS coordinates continuously without explicit user consent.",
                        "t": "Protect user privacy and prevent app store rejection while meeting client analytics goals.",
                        "a": "Explained Apple/Google store rejection penalties; proposed geofencing triggers only on user intent.",
                        "r": "Client approved the privacy-first approach; app approved on App Store on first review."
                    }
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
                f"Successfully seeded Part 3: {total_q} questions with {total_a} answers! Milestone 75 reached!"
            )
        )
