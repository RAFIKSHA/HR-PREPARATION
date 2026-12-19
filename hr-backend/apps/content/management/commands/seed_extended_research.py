"""
Management command to seed extended research-backed Personal and Situation-based questions.
Curated from top Indian placement drives, YouTube interview channels (CareerRide, Knowledge Gate, Striver),
AmbitionBox, PrepInsta, and Glassdoor candidate reports.

Features:
- Personal Questions with explicit Rules, Frameworks, and concrete Examples.
- Situation-based STAR scenario questions (High pressure, Production failure, Disagreements, Ambiguity).
- Every question contains ALL 6 REALISTIC ANSWER VERSIONS:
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
    help = "Seed extended research-backed personal and situation-based HR questions with rules and 6 answer versions."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Starting extended research seed..."))

        # 1. Ensure Categories exist (including new Personal & Situational categories)
        new_categories = [
            ("Personal Background & Mindset", "personal-background", "Questions testing self-awareness, life decisions, gaps, motivations, and integrity.", 7),
            ("Situational & Scenario Judgment", "situational-judgment", "Real-world workplace scenarios: tight deadlines, production failures, difficult teammates, and ambiguity.", 8),
        ]
        for name, slug, desc, order in new_categories:
            Category.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "description": desc, "order": order},
            )

        cats = {c.slug: c for c in Category.objects.all()}
        roles = {r.slug: r for r in Role.objects.all()}
        comps = {c.slug: c for c in Company.objects.all()}

        # 2. Detailed Questions List
        extended_questions = [
            # =========================================================================
            # SECTION 1: PERSONAL QUESTIONS (WITH EXPLICIT RULES & CONCRETE EXAMPLES)
            # =========================================================================
            {
                "text": "Tell me something about yourself that is not mentioned anywhere on your resume.",
                "slug": "something-not-on-your-resume",
                "category": "personal-background",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "One thing not on my resume is that I have been practicing distance running and completed my first 10K marathon during my third year. Training for it required waking up at 5:30 AM four days a week, regardless of how late I studied the night before. That experience taught me two vital habits: physical discipline and mental endurance when tackling steep challenges. When debugging stubborn code or managing project deadlines today, I bring that same patient, steady mindset without getting overwhelmed.",
                        "key_points": [
                            "Rule: The 90-Second Hook-Story-Takeaway structure",
                            "Share a genuine personal discipline (running, chess, writing, music)",
                            "Connect the personal habit directly to professional perseverance",
                            "Never repeat college degrees or CGPA already on page one",
                        ],
                        "why_it_works": "Rule Applied: The Personality Behind the Paper. Interviewers use this to test spontaneity and genuine character. Distance running proves discipline, patience, and stamina under stress without sounding braggy.",
                        "common_mistakes": [
                            "Repeating technical skills or college details from the resume",
                            "Sharing controversial political, religious, or personal relationship details",
                            "Saying 'Everything about me is already in my resume'",
                        ],
                        "personalization_tips": "Rule: Choose one real hobby that required consistent practice over 6+ months (e.g., competitive chess, sketching, trekking, classical music).",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Something not reflected on my resume is my involvement in mentoring engineering students from underprivileged rural backgrounds through an open community forum. Over the past two years, I have hosted weekend sessions helping 20+ students learn Git fundamentals, build basic web portfolios, and prepare for interviews. Mentoring others forced me to explain technical concepts with extreme clarity and heightened my empathy for junior developers. It has made me a much more patient code reviewer and collaborative team member in my day-to-day engineering role.",
                        "key_points": [
                            "Rule: Leadership through Community",
                            "Demonstrate mentorship and communication skills outside daily tasks",
                            "Highlight empathy and how it improves code review collaboration",
                        ],
                        "why_it_works": "Rule Applied: Emotional Intelligence & Culture Add. Companies want senior contributors who lift teammates up rather than just writing solo code.",
                        "common_mistakes": ["Focusing on personal complaints about lack of free time"],
                        "personalization_tips": "Mention any volunteering, tech meetups, or peer mentoring you engaged in.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "While my resume lists my enterprise technical stack, it doesn't mention that I run a self-hosted Linux home-lab on a set of refurbished mini-PCs. In my spare time, I experiment with custom DNS routing, private VPN tunneling, and lightweight Kubernetes clusters. Running into hardware driver issues, disk corruption, and power-cut recovery taught me system resilience far deeper than managed cloud dashboards ever could. It instilled a first-principles instinct for why servers fail and how to design fault-tolerant systems.",
                        "key_points": [
                            "Rule: Genuine Engineering Curiosity",
                            "Self-hosted home lab or open-source curiosity",
                            "Learning operating systems and networking fundamentals from scratch",
                        ],
                        "why_it_works": "Proves authentic passion for computer science that extends beyond 9-to-5 job duties.",
                        "common_mistakes": ["Using excessive jargon without explaining what you learned from the setup"],
                        "personalization_tips": "Reference Raspberry Pi, Linux distros, or custom scripts you built for personal fun.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "Something not written on my resume is that I enjoy playing chess. In college, I represented my department in the annual tournament. Chess taught me that every move has a consequence, and you must think two or three steps ahead before taking action. I apply the same patience when I write code: I think through the logic first on paper before typing on the computer.",
                        "key_points": [
                            "Rule: Simplicity & Direct Connection",
                            "Relatable everyday hobby (Chess)",
                            "Thinking before acting / planning before coding",
                        ],
                        "why_it_works": "Simple, honest, and gives a clear picture of a thoughtful, calm personality.",
                        "common_mistakes": ["Apologizing for simple English"],
                        "personalization_tips": "Replace chess with any strategic board game, sport, or puzzle you enjoy.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Beyond my professional trajectory, I have dedicated time over the past three years to participating in local Toastmasters public speaking workshops. While technical delivery has always been my core focus, I recognized early that strategic leadership requires articulate, persuasive communication and active listening. Honing those skills outside the office has significantly enhanced my executive stakeholder presence, cross-functional diplomacy, and negotiation effectiveness.",
                        "key_points": [
                            "Rule: Continuous Executive Upskilling",
                            "Proactive investment in communication & public speaking",
                            "Cross-functional diplomacy",
                        ],
                        "why_it_works": "Shows the candidate treats self-improvement as an intentional ongoing discipline.",
                        "common_mistakes": ["Sounding too formal or disconnected from team empathy"],
                        "personalization_tips": "Mention leadership seminars, public speaking clubs, or debate experience.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "One thing not on my resume is that I manage a small technology newsletter for students in our college department. Every Friday, I curate three interesting open-source tools or engineering articles and summarize them in simple terms. Reading through different technical writeups every week has kept my curiosity high and taught me how fast our industry moves. As an intern, I bring that same eager curiosity and habit of daily learning.",
                        "key_points": [
                            "Rule: Curiosity & Consistency",
                            "Student initiative showing passion for technology trends",
                            "Demonstrating eagerness to learn as an intern",
                        ],
                        "why_it_works": "Interns who read and share technical knowledge stand out immediately from peers who only study for exams.",
                        "common_mistakes": ["Calling a 5-subscriber newsletter an 'international media agency'"],
                        "personalization_tips": "Mention your favorite tech blog or community newsletter.",
                    },
                },
            },
            # Q2 - 2x Salary Question
            {
                "text": "If another company offers you double your salary after three months, will you leave us?",
                "slug": "if-offered-double-salary-will-you-leave",
                "category": "personal-background",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "I understand why compensation is an important consideration for everyone, but at this stage of my career, my primary currency is learning, stability, and solid mentorship. In the first three months, I will barely have completed initial training and started understanding your codebase. Jumping to another company solely for quick money would interrupt my foundational learning and damage my professional reputation. I am looking to build a multi-year foundation with an organization where I can master my craft, contribute to live products, and grow through merit.",
                        "key_points": [
                            "Rule: The Balanced Motivation Rule (Don't lie with 'Money means nothing', don't say 'Yes immediately')",
                            "Recognize learning currency over short-term cash during early career",
                            "Understanding that job hopping after 3 months destroys professional credibility",
                            "Focus on multi-year stability and mentorship",
                        ],
                        "why_it_works": "Rule Applied: Psychological Trap De-escalation. Acknowledge that money matters to all humans, but articulate why leaving at 3 months is career suicide due to broken learning cycles.",
                        "common_mistakes": [
                            "Saying 'No, I don't care about money at all' (sounds obviously dishonest)",
                            "Saying 'Yes, of course, anyone would leave for double pay' (signals zero loyalty and wasted training costs)",
                        ],
                        "personalization_tips": "Emphasize your goal of staying through complete project delivery cycles.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Compensation is certainly an important recognition of value, but throughout my career I have learned that a higher paycheck rarely compensates for poor culture, unstable leadership, or stagnating engineering challenges. When I commit to a role, I commit to completing business deliverables and scaling systems through full architectural lifecycles. If I find high engineering standards, supportive leadership, and clear performance pathways here, short-term market noise will not distract me from long-term value creation.",
                        "key_points": [
                            "Rule: Total Value Proposition over Base Cash",
                            "Cultural stability and engineering challenges over speculative pay hikes",
                            "Commitment to multi-quarter delivery lifecycles",
                        ],
                        "why_it_works": "Exhibits seasoned maturity. Experienced interviewers know that mercenaries leave quickly, whereas high performers look for environment and growth.",
                        "common_mistakes": ["Sounding like you are lecturing the recruiter"],
                        "personalization_tips": "Mention that you stayed at your previous firm through multiple product versions.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "From an engineering perspective, the first 6 to 12 months at a company are when an engineer absorbs domain context, understands system architecture, and builds trust with peers. Leaving after three months means leaving right before you can write truly impactful code. Furthermore, compensation in high-performing engineering teams naturally catches up when you solve mission-critical bottlenecks and deliver reliable systems. I prioritize deep system ownership over superficial job-switching.",
                        "key_points": [
                            "Rule: Engineering Context ROI",
                            "First 6-12 months are invested in architecture understanding",
                            "Real technical impact requires staying to see systems run in production",
                        ],
                        "why_it_works": "Demonstrates that the candidate views software engineering as an investment in domain mastery.",
                        "common_mistakes": ["Ignoring compensation entirely"],
                        "personalization_tips": "Mention the complexity of enterprise codebase onboarding.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "Money is important for everyone, but stability and good learning are more important to me right now. In three months, I will just be starting to understand my work and my teammates. If I change jobs every few months for money, nobody will trust me as a reliable employee. I want to work here for a long time, learn properly, and earn good salary through my hard work and promotions.",
                        "key_points": [
                            "Rule: Honesty & Common Sense",
                            "Trust and reputation are more valuable than a quick jump",
                            "Earning promotions through performance",
                        ],
                        "why_it_works": "Clear, honest, and reflects grounded Indian family values regarding employment stability.",
                        "common_mistakes": ["Saying money does not matter to your family"],
                        "personalization_tips": "Speak with conviction and a calm, polite smile.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Professional integrity and reputational equity are the cornerstones of a successful career. Engaging in transient job-hopping for short-term arbitrage signals transactional unreliability to the industry. I evaluate opportunities holistically—weighing organizational stability, strategic vision, leadership ethics, and long-term wealth creation through sustained contribution. I intend to build an enduring partnership with this organization.",
                        "key_points": [
                            "Rule: Reputational Equity",
                            "Transactional job-hopping damages executive reputation",
                            "Holistic evaluation of organizational health",
                        ],
                        "why_it_works": "Speaks the corporate language of long-term partnership and reputational capital.",
                        "common_mistakes": ["Using overly complex legal jargon"],
                        "personalization_tips": "Align with company retention and leadership track values.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "As an intern, my goal is not searching for highest pay bids, but finding the team that will teach me real-world engineering standards and help me grow into a dependable junior developer. A company that invests time to mentor me deserves my loyalty and full commitment. I want to earn a full-time position here rather than chasing short-term offers.",
                        "key_points": [
                            "Rule: Gratitude for Mentorship",
                            "Internship value is mentorship, not mercenary bidding",
                            "Commitment to earning a full-time role",
                        ],
                        "why_it_works": "Shows tremendous gratitude and loyalty, which mentors love seeing in interns.",
                        "common_mistakes": ["Asking if other interns got higher stipends"],
                        "personalization_tips": "Express excitement for the specific project domain you are interning in.",
                    },
                },
            },
            # Q3 - Academic Gap / Low Marks
            {
                "text": "How do you explain the gap in your education or the drop in your marks during engineering?",
                "slug": "explaining-educational-gap-or-low-marks",
                "category": "personal-background",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "After completing my 12th standard, I took a one-year gap to prepare intensively for competitive engineering entrance examinations. While I did not secure a seat in my target top-tier institute, that year was one of the most formative periods of my life. It taught me self-discipline, how to handle disappointment constructively, and how to study independently for 10 hours a day. When I joined my college, I applied those disciplined study habits, maintained an 8.2 CGPA, and actively built hands-on web projects. The gap taught me resilience, which I now carry into my professional career.",
                        "key_points": [
                            "Rule: The Honest Pivot Rule (Brief truth ➔ What it taught you ➔ Proof of bounce-back)",
                            "Be completely transparent about entrance exam prep or personal reasons",
                            "Show concrete evidence of recovery (CGPA improvement, completed projects)",
                            "Never make up fake medical or family excuses that contradict application documents",
                        ],
                        "why_it_works": "Rule Applied: Turn Gaps into Grit. Thousands of Indian students take entrance prep drops. Recruiters respect candidates who own the decision honestly and demonstrate subsequent academic bounce-back.",
                        "common_mistakes": [
                            "Blaming teachers, professors, or exam papers for low marks",
                            "Giving long, defensive, emotional stories",
                            "Lying about dates that will fail Background Verification (BGV)",
                        ],
                        "personalization_tips": "Rule: If your dip was in college semesters, state the exact reason (e.g., transition to online classes, initial difficulty with programming) and show how your grades trended upward afterwards.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Earlier in my academic journey, my grades dipped during my third semester because I initially struggled to balance heavy theoretical coursework with hands-on software development. Rather than staying discouraged, I overhauled my time management, formed peer study groups for core subjects, and improved my scores in subsequent semesters. Once I entered the industry, I demonstrated that practical problem-solving, clean code, and reliable system delivery are where my true strengths lie, as proven by my track record of consistent ratings at my current employer.",
                        "key_points": [
                            "Rule: Industry Track Record Overrides Old College Transcripts",
                            "Acknowledge the learning curve maturely",
                            "Highlight consistent professional performance ratings",
                        ],
                        "why_it_works": "Lateral hiring managers care 10x more about production delivery than a single semester grade from years ago.",
                        "common_mistakes": ["Sounding defensive about a 5-year-old transcript"],
                        "personalization_tips": "Mention performance ratings or client appreciation emails from your job.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "During my second year, my academic exam scores took a temporary hit because I was spending late nights deep in competitive programming on LeetCode and building our college robotics club controller. I realized that ignoring semester theory was a mistake in balance. I reorganized my schedule to ensure core engineering coursework received dedicated daily hours. That period solidified my deep passion for algorithms and data structures, but also taught me the necessity of disciplined execution across all responsibilities.",
                        "key_points": [
                            "Rule: Passion with Re-established Balance",
                            "Coding passion caused initial imbalance",
                            "Course correction to maintain both practical coding and theoretical grades",
                        ],
                        "why_it_works": "Shows the candidate loves coding so much they got carried away, but possessed the maturity to course-correct.",
                        "common_mistakes": ["Boasting that college syllabus is 'useless' compared to competitive coding"],
                        "personalization_tips": "Mention the specific coding competition or hackathon you were preparing for.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "I took a one-year gap after my 12th standard to prepare for engineering entrance exams. Even though I could not clear the top exam, I learned how to work hard and study independently without giving up. In college, I worked consistently and maintained good marks. I am completely honest about this gap, and my full focus now is to work sincerely in my job.",
                        "key_points": [
                            "Rule: Clean, Sincere Transparency",
                            "Direct admission with zero excuses",
                            "Focus on present dedication and sincere work ethic",
                        ],
                        "why_it_works": "Authentic, humble, and completely satisfies Indian IT background verification checks.",
                        "common_mistakes": ["Trying to hide dates or get flustered"],
                        "personalization_tips": "Keep your answer under 45 seconds.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Life trajectories occasionally feature transitional phases. I experienced a planned gap following my higher secondary education to evaluate competitive pathways and personal goals. That period instilled a high degree of maturity, introspection, and personal accountability. When I resumed formal academics, I applied that maturity to achieve steady academic outcomes and lead student initiatives. It reinforced my ability to navigate career transitions with composure and focus.",
                        "key_points": [
                            "Rule: Personal Accountability & Composure",
                            "Framing transitional phases as maturity builders",
                            "Steady subsequent performance",
                        ],
                        "why_it_works": "Demonstrates poised, professional self-assurance.",
                        "common_mistakes": ["Over-philosophizing without answering the question"],
                        "personalization_tips": "Mention leadership responsibilities taken on after the gap.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "In my second year, my grades dropped slightly when I transitioned from fundamental science courses to advanced computer architecture. I reached out to our professors during office hours, asked senior students for guidance, and systematically revised previous question papers. My marks rebounded in the following semesters. That experience taught me not to hesitate when asking for help—a habit I actively maintain in my internship work.",
                        "key_points": [
                            "Rule: Proactive Help-Seeking",
                            "Reaching out to mentors and professors when stuck",
                            "Using lessons learned directly in the internship",
                        ],
                        "why_it_works": "Proves the student is coachable and proactively solves blockers rather than hiding in silence.",
                        "common_mistakes": ["Blaming difficult exam question setters"],
                        "personalization_tips": "Mention the specific subject (e.g. Operating Systems, Microprocessors) you improved in.",
                    },
                },
            },
            # Q4 - Non-CS to IT Transition
            {
                "text": "Why do you want to enter the software and IT sector coming from a Mechanical, Civil, or Non-CS background?",
                "slug": "why-it-sector-from-non-cs-background",
                "category": "personal-background",
                "role": "full-stack-engineer",
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "While my formal degree is in Mechanical Engineering, my journey into software began during our third-semester computational simulation lab. I saw how writing Python scripts could analyze complex fluid dynamics in seconds rather than days of manual calculations. I realized that software is the universal problem-solving language of modern engineering. I spent the last eighteen months self-learning Python, data structures, SQL, and web development. My non-CS branch gave me strong mathematical modeling and physical problem-solving rigor, which I have now paired with practical coding skills. I am eager to apply this dual perspective in an IT career.",
                        "key_points": [
                            "Rule: The Bridge Rule (Don't say 'No jobs in core branch', build a positive bridge)",
                            "Show the exact catalyst project where you discovered programming",
                            "Frame non-CS background as an analytical advantage (math, physics, logic)",
                            "Proof of self-learning: list concrete languages, projects, and certifications",
                        ],
                        "why_it_works": "Rule Applied: The Self-Taught Advantage. IT recruiters hire thousands of non-CS engineers every year, but reject candidates who sound like they are only applying because they couldn't find a mechanical job.",
                        "common_mistakes": [
                            "Saying 'There are no core engineering jobs or core salaries are too low in India'",
                            "Saying 'My parents forced me to do Mechanical but I always wanted IT'",
                            "Not being able to name a single programming language or project you built",
                        ],
                        "personalization_tips": "Replace Mechanical with your exact branch (Civil, Electrical, Chemical, B.Sc) and mention your specific software project.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Coming from an engineering background outside computer science taught me how physical systems, constraints, and operational realities interact. When I transitioned into software 3 years ago, I brought that discipline with me. In software engineering, writing code is only 30% of the job; the rest is logical decomposition, reliability engineering, and understanding real-world user workflows. Having proven myself through production releases and system optimizations, my non-traditional background remains an asset in cross-domain collaboration.",
                        "key_points": [
                            "Rule: Real-World Systems Discipline",
                            "Software engineering is logical decomposition and reliability",
                            "Cross-domain collaboration strength",
                        ],
                        "why_it_works": "Positions non-traditional background as diverse thinking that enhances software architecture.",
                        "common_mistakes": ["Dwelling too long on college instead of recent software achievements"],
                        "personalization_tips": "Highlight how your analytical background helped you debug a production issue.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Software engineering is applied logic, discrete mathematics, and systems design—principles that are branch-agnostic. In core engineering, we studied thermodynamics and electrical circuits, which are all governed by state machines, flow rates, and boundary constraints. Translating those concepts into concurrency models, database transaction states, and networking protocols felt natural. I verified my technical foundation by solving data structures algorithms and building full-stack web architectures from scratch.",
                        "key_points": [
                            "Rule: First-Principles Systems Parallels",
                            "State machines and flow constraints are universal",
                            "Proven technical parity via algorithms and full-stack projects",
                        ],
                        "why_it_works": "Proves deep intellectual depth that commands technical respect.",
                        "common_mistakes": ["Sounding too theoretical without mentioning actual code"],
                        "personalization_tips": "Reference a specific algorithm or system architecture you mastered.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "During my studies in engineering, I learned how to solve logical problems. When I started learning Python and making web pages, I realized I really enjoy programming because you can see your results immediately on screen. I worked hard to learn coding by myself through online tutorials and practice. I know my basics of SQL and Python well, and I am ready to work hard in software training.",
                        "key_points": [
                            "Rule: Honest Joy of Programming",
                            "Instant feedback of writing code",
                            "Self-learning through online tutorials",
                            "Readiness for company training",
                        ],
                        "why_it_works": "Simple, heartwarming, and directly matches the profile IT service recruiters look for in campus drives.",
                        "common_mistakes": ["Pretending to have mastered everything"],
                        "personalization_tips": "Keep it cheerful and confident.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "The modern enterprise is defined by digital transformation across every industrial vertical. Transitioning into technology was a strategic and proactive career decision aligned with market evolution. My engineering education instilled strong analytical discipline and project management rigor, which complements the agile software lifecycle. I offer an adaptable, multidisciplinary perspective that bridges business logic with technological execution.",
                        "key_points": [
                            "Rule: Strategic Career Alignment",
                            "Digital transformation across industries",
                            "Multidisciplinary problem-solving",
                        ],
                        "why_it_works": "Framed as a deliberate, calculated strategic evolution rather than an accident.",
                        "common_mistakes": ["Using generic buzzwords without substance"],
                        "personalization_tips": "Mention industrial automation or digital supply chain awareness.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "When I took an introductory programming course in college, I found myself coding long after classes ended because I genuinely loved building things. Even though my major is non-CS, I dedicated my evenings to building small web tools and learning Git. An internship in your team is the exact platform where I can prove my dedication and transition my self-taught skills into professional software development.",
                        "key_points": [
                            "Rule: Eagerness to Prove Dedication",
                            "Coding in free evenings out of genuine interest",
                            "Internship as the proving ground",
                        ],
                        "why_it_works": "Shows the intern is intrinsically motivated and willing to work harder than peers to succeed.",
                        "common_mistakes": ["Saying you only want the certificate"],
                        "personalization_tips": "Mention the specific personal project you coded in your spare time.",
                    },
                },
            },
            # =========================================================================
            # SECTION 2: SITUATION-BASED QUESTIONS (STAR METHOD SCENARIOS)
            # =========================================================================
            # S1: Production Failure / Broken Code
            {
                "text": "Tell me about a time you made a critical mistake or pushed code that caused an issue. How did you handle it?",
                "slug": "time-you-made-a-critical-mistake-broken-code",
                "category": "situational-judgment",
                "role": "sde-backend",
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "situation": "During our college project evaluation demo, I updated a database query 30 minutes before the presentation without running our full test suite locally.",
                        "task": "The user registration page crashed on live demo due to a missing SQL column reference, and the examiners were waiting.",
                        "action": "I immediately owned up to the mistake instead of making excuses. I calmly used Git to roll back to our previous stable commit within two minutes, demonstrated the working feature, and later explained to the panel exactly what caused the syntax error and how I would write regression tests to catch it in future.",
                        "result": "The professors appreciated my calm composure under pressure and honesty, awarding our project an A- grade while commending our quick Git recovery.",
                        "sample_response": "During my final semester project presentation, I made the mistake of pushing an unverified database column change 30 minutes before the live faculty demo. When the examiners attempted to register a user, the application threw a 500 error. Rather than panicking or blaming my teammates, I took immediate ownership. I stated calmly, 'I made a schema update that failed to migrate properly; let me revert to our stable release.' Using Git, I rolled back to the previous tag within two minutes, restoring full functionality. After the demo, I wrote automated test assertions to prevent unmigrated schema calls. The evaluation panel commended my composure and accountability under fire.",
                        "key_points": [
                            "Rule: The Blameless Ownership Rule (Acknowledge immediately ➔ Revert calmly ➔ Prevent permanently)",
                            "Never blame teammates, bad internet, or laptops",
                            "Use version control (Git rollback) as the recovery mechanism",
                            "Implement preventative automated checks so it never happens again",
                        ],
                        "why_it_works": "Rule Applied: Accountability is the Ultimate Seniority Signal. Every developer writes bugs; only dependable developers own up instantly, roll back gracefully, and fix the root cause.",
                        "common_mistakes": [
                            "Saying 'I have never made a mistake or pushed broken code' (instant disqualification)",
                            "Blaming teammates or the environment",
                            "Not mentioning what preventative action was taken after the incident",
                        ],
                        "personalization_tips": "Adapt to a real bug or configuration error you caused in a college lab or hackathon.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "situation": "During a scheduled Friday afternoon deployment, a database migration I authored caused table lock contention on our primary PostgreSQL orders table, resulting in connection timeouts for 4% of active users.",
                        "task": "Mitigate user impact immediately and restore database throughput within our 15-minute SLA.",
                        "action": "I immediately declared an incident on Slack, initiated our rollback runbook, and terminated the locking DDL process. Once traffic normalized, I analyzed pg_stat_activity, identified that an unindexed foreign key column alteration required a full table scan, and rewrote the migration using PostgreSQL's CREATE INDEX CONCURRENTLY with partitioned batches during off-peak hours.",
                        "result": "Full availability was restored in 8 minutes with zero data corruption, and I codified concurrent migration standards into our team's engineering checklist.",
                        "sample_response": "At [Company], a database index migration I prepared caused an unexpected table lock on our production orders table, creating a latency spike for 4% of checkout traffic. I immediately initiated our rollback protocol and notified customer engineering. Once system throughput stabilized, I led the post-mortem. I identified that the foreign key constraint required an exclusive table lock under high concurrency. I restructured the migration using asynchronous concurrent indexing during off-peak maintenance windows and added automated pre-deployment DDL lock checks in our CI pipeline. Outages from schema alterations dropped to zero across subsequent quarters.",
                        "key_points": [
                            "Rule: Blameless Post-Mortem & Systemic Prevention",
                            "Immediate rollback execution within SLA",
                            "Root cause diagnosis (DDL lock contention)",
                            "Institutionalizing team-wide preventative guardrails",
                        ],
                        "why_it_works": "Demonstrates high production maturity, respect for customer uptime, and continuous engineering improvement.",
                        "common_mistakes": ["Treating production incidents casually or trying to downplay the impact"],
                        "personalization_tips": "Mention your team's alerting system (Datadog, PagerDuty, Grafana).",
                    },
                    AnswerProfile.TECHNICAL: {
                        "situation": "An asynchronous background task worker I wrote contained an unhandled null pointer exception when processing corrupted third-party webhook payloads, causing the worker thread pool to starve.",
                        "task": "Isolate the thread starvation and prevent webhook event loss without restarting the entire message broker cluster.",
                        "action": "I deployed a hotfix introducing safe try-catch wrappers with exponential backoff and routed failing payloads to a Dead Letter Queue (DLQ) for asynchronous inspection. I then added strict Pydantic/JSON schema validation at the ingestion boundary.",
                        "result": "Broker throughput recovered instantly, zero customer webhooks were lost, and all 140 malformed events in the DLQ were safely reprocessed.",
                        "sample_response": "In our event ingestion pipeline, a background worker I authored failed to catch an edge-case null attribute in an external webhook payload, which caused thread workers to hang waiting on socket timeouts. As queue depth backed up, I immediately re-routed the poison pill messages into a Dead Letter Queue to allow valid transactions to proceed unhindered. I then patched the worker with defensive schema validation and comprehensive boundary tests. All stalled events were reprocessed from the DLQ with zero data loss.",
                        "key_points": [
                            "Rule: Dead Letter Queue Isolation",
                            "Defensive programming with strict boundary schema validation",
                            "Zero data loss remediation",
                        ],
                        "why_it_works": "Shows masterful distributed system failure containment.",
                        "common_mistakes": ["Rebooting servers without fixing root cause"],
                        "personalization_tips": "Mention RabbitMQ, Kafka, or AWS SQS dead letter queues.",
                    },
                    AnswerProfile.SIMPLE: {
                        "situation": "In our college project, I accidentally deleted a database table with sample user data while testing SQL commands.",
                        "task": "I had to restore the data quickly before our team meeting.",
                        "action": "Instead of hiding it from my teammates, I told them immediately. Fortunately, I had taken a backup file earlier that morning. I restored the backup using MySQL import within ten minutes.",
                        "result": "The project was back up, my teammates thanked me for having backups, and I learned to always take backups before running database commands.",
                        "sample_response": "During our college project, I was practicing SQL commands and accidentally dropped our test database table. I felt nervous, but I knew hiding it would waste everyone's time. I immediately informed my team members and apologized. Luckily, I had exported a database backup that morning. I restored the table within 10 minutes. That mistake taught me a lifelong rule: always verify database backups and never run destructive commands on live databases.",
                        "key_points": [
                            "Rule: Courage & Honest Communication",
                            "Immediate confession with zero cover-up",
                            "Highlighting backup habits saving the day",
                        ],
                        "why_it_works": "Relatable, authentic, and demonstrates excellent foundational integrity.",
                        "common_mistakes": ["Claiming you never deleted anything by mistake"],
                        "personalization_tips": "Speak clearly and show that you learned a permanent habit.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "situation": "A miscommunication between our technical team and a client vendor led to misaligned API contract assumptions that threatened an agreed contractual release date.",
                        "task": "Resolve the contract discrepancy without escalating into contractual penalties or relationship friction.",
                        "action": "I convened an urgent alignment session with the vendor's technical lead, mapped the mismatched payload attributes, and authored a lightweight compatibility adapter layer that bridged the differences within 48 hours.",
                        "result": "The integration passed acceptance testing on schedule, and both parties formalized a shared API contract review protocol for all future sprints.",
                        "sample_response": "When misaligned API specifications threatened to delay a major client vendor integration, I took responsibility for resolving the gap. Rather than debating contractual liability, I organized a technical alignment workshop, developed a backward-compatible adapter interface internally, and verified end-to-end telemetry. The delivery proceeded on schedule, preserving client trust and creating a formalized interface review standard.",
                        "key_points": [
                            "Rule: Solution-First Commercial Diplomacy",
                            "Prioritizing delivery over blame",
                            "Preserving strategic partner trust",
                        ],
                        "why_it_works": "Exhibits leadership maturity and high commercial focus.",
                        "common_mistakes": ["Focusing on vendor blame"],
                        "personalization_tips": "Mention how you handled client communications under stress.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "situation": "During my first month as an intern, I committed sensitive local API testing keys into a shared GitHub repository branch.",
                        "task": "Revoke the credentials immediately and remove the secrets from Git commit history.",
                        "action": "As soon as I realized what happened, I informed our team DevOps engineer. We immediately rotated the API keys in our provider dashboard, used git-filter-repo to purge the commit history, and added pre-commit hooks (.gitignore and secret scanning) to my local development environment.",
                        "result": "No unauthorized access occurred, and my team lead complimented me for reporting the leak within minutes rather than trying to quietly rewrite Git history alone.",
                        "sample_response": "In my second week as an intern, I accidentally pushed a commit containing an API sandbox key to our team repository. I remembered that secret leakage must never be swept under the rug. I walked immediately to our senior DevOps engineer and reported it. We rotated the API key within five minutes and added automated secret scanning hooks to our repo. My mentor told me that reporting security mistakes quickly is what distinguishes a dependable engineer.",
                        "key_points": [
                            "Rule: Immediate Security Transparency",
                            "Never hide credential or security mistakes",
                            "Rotating keys immediately and adding pre-commit scanners",
                        ],
                        "why_it_works": "Security awareness and honesty are the highest priority virtues in enterprise software.",
                        "common_mistakes": ["Trying to delete GitHub commits secretly without rotating the leaked keys"],
                        "personalization_tips": "Mention tools like git-secrets, truffleHog, or Gitleaks.",
                    },
                },
            },
            # S2: Uncooperative Teammate
            {
                "text": "Describe a situation where a team member was not contributing or was uncooperative before a critical deadline.",
                "slug": "uncooperative-team-member-critical-deadline",
                "category": "situational-judgment",
                "role": None,
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "situation": "During our fourth-year mini-project, one of our 4 team members stopped responding on WhatsApp and missed two consecutive project check-ins one week before our preliminary demo.",
                        "task": "Ensure our project modules were completed on time without creating permanent hostility or failing our submission.",
                        "action": "Instead of immediately reporting them to our faculty guide, I met them in person outside the library. I asked if everything was alright. They confessed they were overwhelmed by personal family stress and found their assigned frontend CSS validation confusing. I listened empathetically, broke their task down into three small form checks, and paired up with them for two hours to help them get started.",
                        "result": "Relieved of confusion, they completed their portion within three days. Our team submitted on time with full team participation and a strong internal bond.",
                        "sample_response": "In our college mini-project, a team member went unresponsive one week before our milestone presentation. Rather than complaining to our professor or removing their name from the project, I reached out privately and met them in person. They admitted they were struggling with family difficulties and felt intimidated by the frontend framework. I offered to pair-program with them for an afternoon to break the task into manageable components. With that initial support, their confidence returned, and they finished their module on schedule. We earned top marks as a united team, and it taught me that non-responsiveness is often a sign of someone feeling overwhelmed, not malicious laziness.",
                        "key_points": [
                            "Rule: The Empathy & In-Person De-escalation Rule",
                            "Reach out 1-on-1 privately before escalating to managers/professors",
                            "Identify the root cause (often intimidation, lack of clarity, or personal stress)",
                            "Pair-program or break down work into small achievable chunks",
                        ],
                        "why_it_works": "Rule Applied: Collaborative Leadership. Recruiters despise candidates who rush to blame peers or create drama. Showing empathy and helping a struggling peer succeed proves high leadership capability.",
                        "common_mistakes": [
                            "Saying 'I reported them to the professor immediately and got them removed'",
                            "Saying 'I did their entire work myself and took all the credit'",
                            "Speaking with anger or contempt about classmates",
                        ],
                        "personalization_tips": "Mention a real project where team communication broke down and you bridged the gap.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "situation": "On a client sprint, an engineer from another collaborating team was missing scheduled API handoffs, creating a delivery blocker for our feature release.",
                        "task": "Unblock our sprint pipeline while preserving a collaborative cross-team working relationship.",
                        "action": "I scheduled a 15-minute sync with the engineer. I discovered their team was being pulled into high-severity production support tickets that our team had no visibility into. I proposed defining a temporary mock API contract based on agreed JSON schemas so my team could continue building and testing without waiting for their live deployment.",
                        "result": "Our team delivered frontend workflows on schedule, and when their team stabilized their production tickets, our systems integrated with zero contract rewrites.",
                        "sample_response": "When a dependent team missed critical API handoff milestones, I initiated a collaborative discovery session rather than escalating a complaint to leadership. I learned their engineers were caught in unexpected production fire-fighting. To decouple our sprint dependencies, I proposed establishing a standardized OpenAPI mock interface contract. This allowed my team to complete integration tests independently while granting the other team the breathing room to stabilize their services. We launched on time with zero friction between teams.",
                        "key_points": [
                            "Rule: Decoupling Dependencies via Interface Contracts",
                            "Seek to understand before judging (production firefighting)",
                            "Use mock contracts to maintain development velocity",
                        ],
                        "why_it_works": "Demonstrates seasoned enterprise problem-solving and cross-team empathy.",
                        "common_mistakes": ["Escalating immediately to executive management without attempting peer resolution"],
                        "personalization_tips": "Mention mock servers (e.g. Prism, Postman Mock Server).",
                    },
                    AnswerProfile.TECHNICAL: {
                        "situation": "A peer developer on our repository was submitting oversized 2,000-line pull requests without unit tests, leading to reviewer fatigue and delayed merge cycles.",
                        "task": "Establish code review hygiene without alienating the contributor.",
                        "action": "I organized an informal engineering lunch-and-learn where I demonstrated the benefits of atomic PRs under 400 lines and automated test coverage. I also set up automated GitHub Actions PR size labels and test coverage gates that provided objective automated feedback.",
                        "result": "Average PR review turnaround time dropped from 3 days to under 4 hours, and test coverage across the repository rose to 85%.",
                        "sample_response": "When large, un-tested pull requests were slowing down our team's merge cadence, I addressed the behavior systematically. Rather than criticizing the engineer in review comments, I automated our standards. I introduced automated CI size badges, established pull request templates, and ran a workshop showing how atomic commits make code reviews faster and safer. The engineer adopted atomic PRs enthusiastically once they saw their code got merged in hours instead of days.",
                        "key_points": [
                            "Rule: Automate Standards to Remove Personal Friction",
                            "Use CI gates and pull request templates",
                            "Demonstrate how clean habits benefit the contributor directly",
                        ],
                        "why_it_works": "Shows the candidate builds systems and culture rather than engaging in interpersonal arguments.",
                        "common_mistakes": ["Rejecting PRs with harsh or sarcastic comments"],
                        "personalization_tips": "Mention GitHub PR templates and test coverage badges.",
                    },
                    AnswerProfile.SIMPLE: {
                        "situation": "During our college group assignment, one member was not attending our group meetings and not answering messages.",
                        "task": "We needed their part of the project to submit on time.",
                        "action": "I called them on the phone and spoke nicely. They told me they were finding the subject difficult and felt shy to ask for help. I invited them to sit with me in the college canteen, where we divided their task into simple steps and worked together.",
                        "result": "They completed their part happily, and we submitted our assignment on the required date without any dispute.",
                        "sample_response": "In our college team project, a friend was not contributing because they found programming difficult and felt embarrassed to ask. Instead of getting angry, I called them and spoke politely. I invited them to work together in the library. We broke the work into simple steps, and I explained the difficult parts. They finished their share of the work on time, and our whole team got good marks. I learned that patience and kindness can solve most teamwork problems.",
                        "key_points": [
                            "Rule: Kindness & Direct Conversation",
                            "Reaching out with friendliness rather than anger",
                            "Helping a shy peer regain confidence",
                        ],
                        "why_it_works": "Demonstrates emotional maturity, warmth, and strong collegiality in simple words.",
                        "common_mistakes": ["Saying bad things about your classmate"],
                        "personalization_tips": "Keep the tone calm, understanding, and supportive.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "situation": "A cross-functional project contributor from marketing was consistently late delivering content assets for our quarterly digital campaign.",
                        "task": "Protect the committed launch date while fostering long-term inter-departmental trust.",
                        "action": "I reviewed our workflow and discovered that our engineering sprint cycles were completely out of sync with their weekly editorial planning. I established a shared Kanban board with explicit asset handoff deadlines and 5-day buffer milestones.",
                        "result": "Asset delivery predictability improved by 60%, and the campaign went live on the designated launch date with zero last-minute overtime.",
                        "sample_response": "When cross-departmental delivery delays threatened our quarterly product launch, I investigated the structural misalignment rather than attributing individual fault. I discovered that marketing's planning cadences did not map to our engineering sprint cycles. I introduced a unified visibility board with clear buffer thresholds and joint weekly check-ins. By fixing the workflow, we achieved on-time launch delivery and forged a strong working partnership.",
                        "key_points": [
                            "Rule: Process Alignment over Personal Attribution",
                            "Diagnosing workflow and cadence mismatches",
                            "Implementing shared visibility boards",
                        ],
                        "why_it_works": "Exhibits strategic managerial thinking and organizational design competence.",
                        "common_mistakes": ["Viewing other departments with contempt"],
                        "personalization_tips": "Mention Kanban, Trello, or Jira cross-team workflows.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "situation": "During our intern team project, another intern was struggling to complete their database connection module, which was blocking my API work.",
                        "task": "Keep the project moving forward without making the other intern feel inadequate.",
                        "action": "I shared a working database connection snippet from one of my past college projects and suggested we test their environment variables together during lunch. We found that their local PostgreSQL port was misconfigured.",
                        "result": "We fixed the issue in 15 minutes, both our modules passed testing, and our mentor praised our teamwork during the weekly review.",
                        "sample_response": "During my internship group project, another intern was stuck on their database setup, which blocked our feature. Rather than leaving them behind or complaining to our lead, I asked if I could look at their terminal logs with them. We quickly found a port conflict in their configuration. Fixing it together unblocked our project and created a great partnership throughout the internship.",
                        "key_points": [
                            "Rule: Peer Support at the Intern Level",
                            "Helping a fellow intern debug without condescension",
                            "Unblocking the team project quickly",
                        ],
                        "why_it_works": "Shows the intern is a team player who helps others succeed rather than competing ruthlessly.",
                        "common_mistakes": ["Bragging about being smarter than the other intern"],
                        "personalization_tips": "Mention local environment debugging.",
                    },
                },
            },
            # S3: Vague / Ambiguous Requirements
            {
                "text": "How do you handle a situation where a manager or client gives you ambiguous or unclear requirements?",
                "slug": "handling-ambiguous-unclear-requirements",
                "category": "situational-judgment",
                "role": "business-analyst-apm",
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "situation": "In our college capstone project, our mentor told us to build an 'AI-powered campus safety portal' without any specific functional requirements or tech stack guidelines.",
                        "task": "Define a concrete, deliverable scope before writing any code to prevent wasted semester effort.",
                        "action": "Instead of guessing or sitting idle, our team drafted three distinct user persona workflows (Student, Campus Security, Admin). I built a quick 3-page interactive Figma wireframe and presented it to our mentor with specific questions: 'Does this notification flow match your vision, or should we focus on real-time incident geo-tagging?'",
                        "result": "Our mentor was impressed by our initiative, selected option B with two minor adjustments, and approved our project blueprint on the first review.",
                        "sample_response": "When our college project guide gave us an open-ended brief to create a campus safety system, my team faced high ambiguity. Rather than writing random code or waiting for detailed instructions, I took the lead in clarifying the scope. I drafted three concrete user workflows and built a quick visual prototype showing core user journeys. I scheduled a 15-minute review with our guide and asked targeted clarifying questions. Having a visual prototype made the conversation concrete. Our mentor approved our roadmap immediately, saving us weeks of rework.",
                        "key_points": [
                            "Rule: The Proactive Prototype Rule (Never come empty-handed; bring a draft/wireframe to anchor feedback)",
                            "Don't wait silently for someone to give detailed instructions",
                            "Use visual wireframes or concrete user workflows to disambiguate scope",
                            "Ask targeted A/B questions ('Should we prioritize flow X or flow Y?')",
                        ],
                        "why_it_works": "Rule Applied: Bias for Action over Apathy. Leaders in tech love engineers who bring structured proposals to ambiguous problems rather than asking 'Tell me what to do'.",
                        "common_mistakes": [
                            "Building an entire project based on assumptions without checking",
                            "Complaining that the manager is bad at communicating",
                            "Sitting idle for days waiting for someone to give instructions",
                        ],
                        "personalization_tips": "Mention Figma, wireframing tools, or sample user stories.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "situation": "A product stakeholder requested a 'smart recommendation widget' for our mobile app checkout screen with zero functional specs or latency thresholds.",
                        "task": "Translate high-level business desires into precise engineering specifications and acceptance criteria.",
                        "action": "I authored a 2-page RFC (Request for Comments) outlining three architectural approaches: a rule-based heuristic model (fastest time-to-market), an offline batch model, and a real-time ML inference pipeline. I mapped each option against latency impact, infrastructure cost, and engineering effort.",
                        "result": "The executive sponsor chose the rule-based MVP, allowing us to validate user conversion in 2 weeks while saving our team 3 months of premature ML development.",
                        "sample_response": "When faced with ambiguous product requests, my approach is to bridge business intent with engineering trade-offs via a lightweight RFC document. When requested to build a recommendation engine with vague specs, I outlined three implementation tiers with explicit trade-offs: delivery timelines, computational cost, and user latency. Presenting concrete options empowered the product team to choose an MVP tier that launched in two weeks and achieved 80% of the desired business metrics with minimal engineering overhead.",
                        "key_points": [
                            "Rule: RFC (Request for Comments) Framework",
                            "Present tiered engineering options (MVP vs Ideal Architecture)",
                            "Highlighting cost, latency, and delivery trade-offs",
                        ],
                        "why_it_works": "Proves the candidate acts as a strategic engineering partner rather than a passive ticket-taker.",
                        "common_mistakes": ["Over-engineering a massive architecture when a simple rule-based model suffices"],
                        "personalization_tips": "Mention your company's design document or RFC process.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "situation": "An enterprise client requested 'real-time audit logging' without defining event schemas, retention policies, or query throughput SLAs.",
                        "task": "Establish concrete system boundaries and interface contracts before database provisioning.",
                        "action": "I designed a JSON Schema draft for event payloads and documented explicit non-functional assumptions: 99.9% availability, 50ms ingestion latency, and 90-day cold storage archival. I reviewed these assumptions with the client's technical architect during a joint engineering workshop.",
                        "result": "The client approved the non-functional contract, preventing scope creep and enabling our backend team to build with confident domain boundaries.",
                        "sample_response": "In technical systems, ambiguity leads to architectural drift. When tasked with real-time audit logging without detailed requirements, I drafted explicit non-functional requirements (NFRs) covering throughput, retention periods, and payload schema validation. Presenting these formal assumptions to the client forced all implicit expectations into the open. We agreed on an event-driven architecture that satisfied compliance without unanticipated scale bottlenecks.",
                        "key_points": [
                            "Rule: Non-Functional Requirements (NFR) Anchoring",
                            "Formalizing throughput, latency, and retention SLAs",
                            "Preventing architectural drift through interface contracts",
                        ],
                        "why_it_works": "Shows deep technical rigor and contractual foresight.",
                        "common_mistakes": ["Commencing coding before database and SLA boundaries are agreed upon"],
                        "personalization_tips": "Reference OpenAPI schemas or SLA documentation.",
                    },
                    AnswerProfile.SIMPLE: {
                        "situation": "My teacher gave our team an assignment to make a website for a local library, but did not specify what pages were needed.",
                        "task": "I needed to know what the teacher expected before starting our coding.",
                        "action": "I drew three simple page layouts on paper showing Home, Book Search, and User Profile. I showed the sketches to the teacher and asked if this covered what they wanted.",
                        "result": "The teacher smiled, added one small suggestion for book return dates, and gave us full approval. We completed the project without any confusion.",
                        "sample_response": "When instructions are not clear, I never guess. I sketch a simple drawing on paper showing what I think the project should look like. During our college project, I showed our professor a simple paper sketch of the screens we planned to build and asked for their confirmation. They appreciated the initiative and confirmed the requirements immediately. This simple habit saves time and prevents misunderstandings.",
                        "key_points": [
                            "Rule: Paper Sketches Prevent Confusion",
                            "Never guess in silence",
                            "Confirming assumptions early and politely",
                        ],
                        "why_it_works": "Clear, practical, and highly effective for candidates who value direct common sense.",
                        "common_mistakes": ["Waiting until evaluation day to ask what was needed"],
                        "personalization_tips": "Keep it genuine and mention paper or whiteboard sketching.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "situation": "A corporate client provided vague specifications for a vendor compliance portal with shifting stakeholder expectations.",
                        "task": "Establish scope boundaries and governance to prevent project delivery overrun.",
                        "action": "I facilitated a structured Discovery Workshop with key client stakeholders, mapping user journeys and translating business objectives into a formalized Scope Matrix with explicit out-of-scope declarations.",
                        "result": "The scope matrix was signed off by executive sponsors, reducing scope changes during development by 75% and guaranteeing on-time milestone delivery.",
                        "sample_response": "Ambiguity in enterprise engagements presents commercial delivery risk. When requirements were vague for a major compliance deliverable, I instituted a formal Stakeholder Discovery Workshop. We prioritized user journeys and documented a mutually agreed-upon Scope Matrix with clear in-scope and out-of-scope boundaries. This eliminated ambiguity early and protected contractual timelines.",
                        "key_points": [
                            "Rule: Formal Scope Matrix & Out-of-Scope Declarations",
                            "Discovery Workshops for stakeholder alignment",
                            "Mitigating commercial delivery risk",
                        ],
                        "why_it_works": "Demonstrates executive stakeholder control and risk mitigation.",
                        "common_mistakes": ["Allowing endless scope creep without documentation"],
                        "personalization_tips": "Mention business requirement documents (BRD) or scope matrices.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "situation": "My mentor asked me to 'investigate an analytics dashboard discrepancy' without giving specific reproduction steps.",
                        "task": "Understand the exact data discrepancy before digging aimlessly through thousands of log lines.",
                        "action": "I spent 20 minutes inspecting the dashboard, captured screenshots of the conflicting metric values, and wrote a brief message to my mentor: 'I see that active user counts in report A don't match report B between 2 PM and 5 PM yesterday. Should I focus my investigation on the timezone conversion logic in report B?'",
                        "result": "My mentor responded with 'Exactly, check the UTC offset!' which enabled me to isolate and patch the timezone bug in under an hour.",
                        "sample_response": "When given an ambiguous task during my internship, I learned to do initial reconnaissance before asking for clarification. When asked to look into a dashboard discrepancy, I documented the exact mismatch with screenshots and proposed an initial hypothesis to my mentor. Framing my question with specific findings showed I had respected their time, and their quick confirmation allowed me to fix the bug immediately.",
                        "key_points": [
                            "Rule: Initial Reconnaissance Before Asking",
                            "Do 20 minutes of research and bring specific findings/screenshots",
                            "Respect senior mentors' time with targeted hypothesis questions",
                        ],
                        "why_it_works": "Shows the intern is independent, respectful of mentor bandwidth, and highly analytical.",
                        "common_mistakes": ["Asking 'What do I do?' without doing any initial research"],
                        "personalization_tips": "Mention Slack communication with mentors.",
                    },
                },
            },
        ]

        q_count = 0
        v_count = 0

        for q_data in extended_questions:
            cat_obj = cats[q_data["category"]]
            role_obj = roles.get(q_data["role"]) if q_data["role"] else None
            comp_obj = comps.get(q_data["company"]) if q_data["company"] else None

            q_obj, created = Question.objects.update_or_create(
                slug=q_data["slug"],
                defaults={
                    "text": q_data["text"],
                    "category": cat_obj,
                    "role": role_obj,
                    "company": comp_obj,
                    "is_star_method": q_data["is_star_method"],
                    "is_featured": q_data["is_featured"],
                    "status": ContentStatus.PUBLISHED,
                },
            )
            q_count += 1

            for profile, ans_data in q_data["answers"].items():
                AnswerVersion.objects.update_or_create(
                    question=q_obj,
                    profile=profile,
                    defaults={
                        "sample_response": ans_data.get("sample_response", ""),
                        "situation": ans_data.get("situation", ""),
                        "task": ans_data.get("task", ""),
                        "action": ans_data.get("action", ""),
                        "result": ans_data.get("result", ""),
                        "key_points": ans_data.get("key_points", []),
                        "why_it_works": ans_data.get("why_it_works", ""),
                        "common_mistakes": ans_data.get("common_mistakes", []),
                        "personalization_tips": ans_data.get("personalization_tips", ""),
                        "status": ContentStatus.PUBLISHED,
                    },
                )
                v_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded {q_count} extended research questions with {v_count} complete answer versions!"
            )
        )
