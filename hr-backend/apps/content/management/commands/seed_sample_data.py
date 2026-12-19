"""
Management command to seed realistic, high-quality sample data for CodexPetra HR Portal.
hr.codexpetra.com - "Prepare Smart. Speak Confidently. Get Hired."

Creates:
- 7 Core Job Roles
- 4 Company Types & 6 Hiring Companies
- 6 Essential HR Categories
- 20 Questions (Common + Company-Specific) with ALL 6 Answer Versions:
  (Fresher, Experienced, Technical, Simple English, Professional, Internship)
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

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
    help = "Seed ~20 realistic HR questions with all 6 answer versions for Indian job seekers."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Starting database seed..."))

        # 1. Seed Roles (7 Core Roles)
        roles_data = [
            ("Software Development Engineer (SDE / Backend)", "sde-backend", "Backend services, APIs, databases, and distributed architecture.", 1),
            ("Frontend Developer", "frontend-developer", "Modern web user interfaces, component design, responsive styling, and client state.", 2),
            ("Full Stack Engineer", "full-stack-engineer", "End-to-end web applications combining modern frontend and robust backend APIs.", 3),
            ("Data Analyst / BI Engineer", "data-analyst", "SQL, reporting dashboards, business metrics, and data-driven insights.", 4),
            ("Quality Assurance & SDET", "qa-sdet", "Automation testing, regression suites, test plans, and defect lifecycles.", 5),
            ("Cloud & DevOps Engineer", "cloud-devops", "CI/CD pipelines, container orchestration, cloud hosting, and infrastructure reliability.", 6),
            ("Business Analyst / Associate PM", "business-analyst-apm", "Product requirements, stakeholder alignment, user journeys, and feature roadmaps.", 7),
        ]
        roles = {}
        for name, slug, desc, order in roles_data:
            role, _ = Role.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "description": desc, "order": order, "is_active": True},
            )
            roles[slug] = role
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(roles)} core roles."))

        # 2. Seed Company Types
        company_types_data = [
            ("IT Services / WITCH", "it-services", "Large-scale IT consulting, enterprise systems, and global delivery centers."),
            ("Product MNC", "product-mnc", "Global product engineering organizations with high engineering bar."),
            ("High-Growth Startup", "tech-startup", "Fast-moving Indian unicorns and startups prioritizing speed and ownership."),
            ("Enterprise SaaS", "enterprise-saas", "Indian and global B2B SaaS software companies."),
        ]
        types = {}
        for name, slug, desc in company_types_data:
            ct, _ = CompanyType.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "description": desc},
            )
            types[slug] = ct

        # 3. Seed Companies
        companies_data = [
            ("Tata Consultancy Services (TCS)", "tcs", "it-services"),
            ("Infosys", "infosys", "it-services"),
            ("Wipro", "wipro", "it-services"),
            ("Amazon India", "amazon-india", "product-mnc"),
            ("Swiggy", "swiggy", "tech-startup"),
            ("Zoho", "zoho", "enterprise-saas"),
        ]
        companies = {}
        for name, slug, type_slug in companies_data:
            comp, _ = Company.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "company_type": types.get(type_slug)},
            )
            companies[slug] = comp
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(companies)} companies."))

        # 4. Seed Categories
        categories_data = [
            ("Introductions & Background", "introductions", "Tell me about yourself, walk me through your resume, elevator pitch.", 1),
            ("Behavioral & Teamwork", "behavioral-teamwork", "Collaboration, handling disagreements, peer communication, and ownership.", 2),
            ("Conflict & Failure", "conflict-failure", "Mistakes on projects, dealing with difficult stakeholders, handling tight deadlines.", 3),
            ("Career Goals & Fit", "career-goals-fit", "Why this company, 5-year outlook, motivation, and culture alignment.", 4),
            ("Technical & Problem Solving", "technical-problem-solving", "Explaining complex technical choices, dealing with ambiguous requirements.", 5),
            ("Work Ethic & Relocation", "work-ethic-relocation", "Willingness to relocate, shifts, work pressure, and personal resilience.", 6),
        ]
        categories = {}
        for name, slug, desc, order in categories_data:
            cat, _ = Category.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "description": desc, "order": order},
            )
            categories[slug] = cat
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(categories)} categories."))

        # 5. Seed 20 Sample Questions with all 6 versions each
        # We define a helper that constructs rich profiles for a question
        questions_definitions = [
            # Q1
            {
                "text": "Tell me about yourself and walk me through your journey.",
                "slug": "tell-me-about-yourself",
                "category": "introductions",
                "role": None,
                "company": None,  # Common
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "Thank you for the opportunity. I recently completed my B.Tech in Computer Science from [College Name] with an 8.2 CGPA. Throughout college, I developed a strong interest in software engineering and web technologies. For my final year project, my team built a campus event management portal using React and Python Django, where I was responsible for database design and REST API endpoints. Beyond academics, I was an active coordinator in our college coding club, organizing peer workshops. I am eager to begin my career as an associate software engineer where I can contribute to production systems and continuously learn from experienced mentors.",
                        "key_points": ["Degree and academic focus", "Key academic/capstone project and your specific contribution", "Co-curricular/leadership participation", "Forward-looking enthusiasm for entry-level contribution"],
                        "why_it_works": "It stays within 90 seconds, highlights actual hands-on project ownership instead of just listing courses, and demonstrates humility and eager coachability.",
                        "common_mistakes": ["Reciting entire school history from 10th standard", "Speaking for 5+ minutes", "Memorized robotic monotone delivery"],
                        "personalization_tips": "Replace [College Name] and project tech stack with your actual capstone project. Mention one concrete technical module you personally coded.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "I am a software engineer with over 3 years of hands-on experience designing and maintaining high-throughput backend services. In my current role at [Current Company], I work primarily with Python, FastAPI, and PostgreSQL. Over the past year, I led the redesign of our notification pipeline, reducing latency by 35% and supporting over 1.5 million daily push alerts. Before this, I started as an associate engineer where I built reliable CRUD APIs and automated test suites. I enjoy solving architectural bottlenecks and collaborating closely with product managers. I am looking to step into this role to take on larger distributed system challenges.",
                        "key_points": ["Years of experience and core domain", "Current role and primary tech stack", "One major quantifiable achievement (e.g., 35% latency drop)", "Reason for exploring new opportunities"],
                        "why_it_works": "Focuses on measurable business and engineering impact right away. Establishes seniority without arrogance.",
                        "common_mistakes": ["Listing everyday duties instead of outcomes", "Speaking negatively about current employer", "Vague descriptions without numbers or technologies"],
                        "personalization_tips": "Swap metrics (latency, user volume, cost savings) with your own project milestones. Mention your exact backend or frontend stack.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I am a software engineer specializing in scalable backend architectures and API design. My technical foundation centers on Python, Go, and relational database internals. In my recent work, I focused heavily on database query optimization and event-driven microservices using RabbitMQ. When building systems, I prioritize idempotency, comprehensive test coverage, and clean modular code that another developer can pick up easily. I am excited about CodexPetra because your platform handles real-time concurrency challenges that align with my technical focus.",
                        "key_points": ["Core technical specialization", "Engineering principles (clean code, query optimization, test coverage)", "System design focus", "Alignment with hiring team's technical challenges"],
                        "why_it_works": "Shows deep technical competence while remaining easy for an HR manager to understand the value of reliability and maintainability.",
                        "common_mistakes": ["Using obscure acronyms without explaining their relevance", "Focusing only on tools rather than why they were selected"],
                        "personalization_tips": "Highlight the two languages and architectures you are most confident defending in a follow-up technical round.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "Good morning. I graduated with a degree in Computer Science this year. During my studies, I enjoyed working with computers and learning how websites work. I learned Python, HTML, and SQL. I also made a library management project with two classmates, where I wrote the database queries and built the login system. I am a hardworking person who learns quickly. I am looking for a job where I can start my career, work with good teammates, and build useful software.",
                        "key_points": ["Simple educational background", "Practical skills in plain words", "One project explained without jargon", "Positive attitude and willingness to learn"],
                        "why_it_works": "Clear, honest, grammatical, and free of confusing idioms. Perfect for candidates who prefer natural, direct conversational English.",
                        "common_mistakes": ["Trying to use complicated vocabulary and getting stuck", "Apologizing for English fluency", "Speaking too quietly"],
                        "personalization_tips": "Speak at a steady, calm pace. Replace the project example with your own final year or mini-project.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "I am a results-driven technology professional with a background in Computer Engineering. My career focus has centered on delivering dependable enterprise software while maintaining strong cross-functional communication between engineering and business stakeholders. Over my career, I have prioritized high engineering standards, operational rigor, and continuous professional development. In each organization I have served, I have been recognized for dependability and collaborative problem-solving. I welcome the opportunity to bring that dedicated mindset to your team.",
                        "key_points": ["Professional discipline and accountability", "Bridging business requirements with engineering delivery", "Dependability and team alignment"],
                        "why_it_works": "Displays corporate maturity, poise, and readiness to interact with clients and leadership.",
                        "common_mistakes": ["Sounding too corporate or detached from practical engineering work"],
                        "personalization_tips": "Include one sentence about a specific domain you have worked in, such as Banking, Logistics, or Healthcare.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "I am a final-year engineering student. While maintaining good academic performance, I completed a 6-month software development internship at [Startup/Company Name]. During my internship, I worked as part of an agile scrum team, fixing production bugs and creating unit tests for customer-facing modules. That experience taught me how real production git workflows work, how code reviews happen, and how important sprint deadlines are. I am now looking to transition from an intern into a full-time software developer where I can build on this foundation.",
                        "key_points": ["Current academic status", "Internship duration and company type", "Real industry practices learned (git, code reviews, agile)", "Clear goal to become a full-time contributor"],
                        "why_it_works": "Proves you are ahead of other freshers because you have already experienced team code reviews, ticketing systems, and production pipelines.",
                        "common_mistakes": ["Downplaying internship work as just basic tasks", "Exaggerating ownership of tasks the senior engineers did"],
                        "personalization_tips": "Mention the exact ticketing or version control tools you used (e.g., Jira, GitHub, Bitbucket).",
                    },
                },
            },
            # Q2 - STAR
            {
                "text": "Describe a challenging situation or project deadline and how you handled it.",
                "slug": "challenging-situation-or-project-deadline",
                "category": "conflict-failure",
                "role": "sde-backend",
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "situation": "Two weeks before our final semester capstone submission, our third-party SMS verification API unexpectedly deprecated its free tier.",
                        "task": "As the backend lead, I had to replace the authentication service without delaying our project presentation or breaking existing user records.",
                        "action": "I researched open-source alternatives, selected an email OTP library via SMTP, refactored the auth controller within 48 hours, and wrote automated curl scripts to test login flows.",
                        "result": "We successfully demoed the project on schedule, earning an A grade and positive feedback from the external evaluation panel.",
                        "sample_response": "During my final semester capstone project, our SMS verification API suddenly stopped working two weeks before final submission due to a service deprecation. As the backend lead, I had to resolve the authentication pipeline quickly without disrupting the database schema. I researched lightweight alternatives and switched to an SMTP-based email OTP verification module. I worked late over the weekend to refactor the endpoints, update the API documentation for our frontend teammate, and verify edge cases. We delivered the project on the exact scheduled date, successfully demoing user authentication to the examiners.",
                        "key_points": ["Concrete obstacle beyond your control", "Immediate analytical response", "Cross-teammate communication", "Successful deadline delivery"],
                        "why_it_works": "Follows the STAR format cleanly, showing resourcefulness under pressure rather than panic.",
                        "common_mistakes": ["Blaming teammates for delays", "Claiming no challenges ever occurred", "Forgetting to mention the final positive result"],
                        "personalization_tips": "Mention a real technical bug or API issue you faced in college or personal project.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "situation": "Our client was preparing for their annual Diwali flash sale, and an unexpected database connection exhaustion was causing 504 timeouts during load testing.",
                        "task": "I was tasked with identifying the root cause and stabilizing the API within 72 hours before production traffic spiked.",
                        "action": "I profiled the queries using pg_stat_statements, discovered unindexed foreign key lookups and missing connection pooling, implemented PgBouncer, and added Redis caching for read-heavy catalog items.",
                        "result": "Response latency dropped from 950ms to 85ms, and the platform handled 4x peak traffic with zero downtime throughout the sale.",
                        "sample_response": "Ahead of a major client flash sale last year, our backend experienced connection pool exhaustion during peak load simulation, resulting in 504 gateway timeouts. I had 72 hours to diagnose and resolve the bottleneck. I analyzed slow query logs, identified missing indexes on cart lookups, and configured PgBouncer for optimal connection pooling alongside Redis caching for read-intensive product queries. We re-tested under simulated 4x traffic, achieving sub-100ms response times. The sale proceeded with 99.98% uptime, and the client commended our proactive resolution.",
                        "key_points": ["High-stakes business context", "Systematic debugging and root cause discovery", "Architectural resolution", "Zero downtime business impact"],
                        "why_it_works": "Demonstrates composure, deep diagnostic skills, and respect for business revenue impact.",
                        "common_mistakes": ["Focusing on the stress instead of the methodical debugging process"],
                        "personalization_tips": "Adapt the traffic numbers or business milestone to match your company's actual domain.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "situation": "A legacy monolith service was leaking memory, causing container pods to crash loop during high-concurrency ingestion.",
                        "task": "I had to isolate the memory leak without taking down the production cluster.",
                        "action": "I captured heap dumps using memory profiling tools, traced the leak to an unclosed database cursor in a background thread worker, fixed the context manager, and instituted automated memory threshold alerts in Prometheus.",
                        "result": "Pod restart frequency dropped from 12 times a day to zero, and memory utilization stabilized under 400MB per container.",
                        "sample_response": "We encountered severe crash looping on our ingestion pods caused by an intermittent memory leak during peak load. I took ownership of the diagnostic investigation. Using heap profiling, I identified that a background thread worker was failing to release database cursor connections under error scenarios. I refactored the worker to use explicit context managers with safe cleanup blocks, and introduced container memory telemetry alerts in Grafana. The pods stabilized with zero crash loops over subsequent releases.",
                        "key_points": ["Technical depth in diagnostics", "Root cause remediation", "Preventative monitoring setup"],
                        "why_it_works": "Shows the candidate fixes root causes rather than just applying temporary band-aids.",
                        "common_mistakes": ["Getting too bogged down in low-level memory addresses"],
                        "personalization_tips": "Reference the profiling tools you actually know (e.g., Valgrind, cProfile, JProfiler, Go pprof).",
                    },
                    AnswerProfile.SIMPLE: {
                        "situation": "In our team project, one member fell sick right before our project submission week.",
                        "task": "We had to complete their remaining frontend forms so our project would be ready for presentation.",
                        "action": "I spoke with my other teammate. We divided the remaining tasks, I worked extra hours to complete the CSS and validation, and we tested everything carefully together.",
                        "result": "We finished all requirements one day early and submitted without any penalty.",
                        "sample_response": "During our college project, one of our team members fell sick three days before the submission deadline. Their part was creating the user feedback forms. Instead of giving up or complaining, my other teammate and I sat together and redistributed the remaining work. I took over the form validation and UI styling, putting in extra hours in the evening. We completed the full project a day before the deadline, tested it thoroughly, and submitted on time.",
                        "key_points": ["Clear, relatable challenge", "Teamwork and stepping up", "Meeting the deadline"],
                        "why_it_works": "Honest, calm, demonstrates strong team spirit and reliability in clear, simple words.",
                        "common_mistakes": ["Saying bad things about the sick teammate"],
                        "personalization_tips": "Keep sentences short and positive.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "situation": "A sudden regulatory compliance update required our team to implement audit trail logging across all data export endpoints within a compressed two-week sprint.",
                        "task": "Ensure 100% audit compliance without derailing committed client deliverables.",
                        "action": "I organized a risk prioritization meeting with the product manager, scoped an interceptor middleware pattern for non-intrusive logging, and held daily 10-minute check-ins to track progress against compliance requirements.",
                        "result": "The audit feature was rolled out ahead of the regulatory cutoff date with zero regression defects in primary customer workflows.",
                        "sample_response": "When a new regulatory requirement mandated full audit trail logging across our reporting APIs on short notice, our team faced high delivery pressure. I collaborated with the product lead to define MVP compliance boundaries, implemented an interceptor middleware that captured audit events asynchronously without impacting API latency, and maintained clear daily status communication with our compliance officers. We met the legal cutoff date with zero disruption to regular user workflows.",
                        "key_points": ["Stakeholder alignment", "Risk prioritization", "Execution under compliance deadlines"],
                        "why_it_works": "Shows enterprise awareness, structured communication, and operational maturity.",
                        "common_mistakes": ["Complaining about regulatory or client requests"],
                        "personalization_tips": "Replace with any security patch, audit, or client escalation you managed.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "situation": "During my first month as an intern, I was assigned to fix a high-priority bug in our admin dashboard that was scheduled for an upcoming release.",
                        "task": "I had to navigate a large production codebase I was unfamiliar with and deliver a tested fix within three days.",
                        "action": "I reproduced the issue locally, carefully read the git blame and related PR discussions, asked my mentor targeted questions after doing my initial research, and submitted a pull request with unit tests.",
                        "result": "The senior engineer approved my PR on the first review, and the fix went live on time.",
                        "sample_response": "During the third week of my internship, I was assigned a bug ticket where filter dropdowns in the admin dashboard were failing on Safari browsers. The release was three days away. I was unfamiliar with the large codebase, but I systematically reproduced the bug, inspected the CSS flexbox compatibility, and searched our internal documentation. After formulating a proposed solution, I verified my approach with my mentor, wrote the fix with regression tests, and had it merged on time.",
                        "key_points": ["Independent effort before asking for help", "Targeted questions to mentors", "Testing and timely delivery"],
                        "why_it_works": "Demonstrates respect for senior engineers' time while showing proactive initiative.",
                        "common_mistakes": ["Saying you solved it completely alone without mentor guidance or testing"],
                        "personalization_tips": "Mention the specific framework (React, Angular, Django) your internship team utilized.",
                    },
                },
            },
            # Q3 - Common HR
            {
                "text": "Why do you want to work for our company?",
                "slug": "why-do-you-want-to-work-here",
                "category": "career-goals-fit",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "I have been following [Company Name]'s growth and engineering culture closely. What stands out to me is your commitment to structured training programs for fresh graduates and the scale of enterprise products you build for global clients. As someone starting my career, I want to be in an environment where good engineering practices, code reviews, and mentorship are prioritized. I have built foundational skills in computer science and full-stack development, and I am excited to apply them to meaningful client projects while learning from experienced leaders here.",
                        "key_points": ["Specific knowledge about company culture/training", "Desire for mentorship and structured growth", "Alignment between your skills and their mission"],
                        "why_it_works": "Shows genuine interest rather than a generic template applied to 50 companies.",
                        "common_mistakes": ["Saying 'because you are a Fortune 500 company' without elaboration", "Focusing on salary or office perks"],
                        "personalization_tips": "Research one recent initiative or client domain of the company and mention it explicitly.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "At this point in my career, I am looking for a company where my experience in distributed systems can make a direct impact on large-scale problems. [Company Name]'s recent work in modernizing cloud architecture and expanding your digital platform in India caught my attention. Your engineering team values ownership, clean code, and fast iterative delivery. With my 3 years of experience in backend microservices and database optimization, I can hit the ground running and contribute to your upcoming product milestones from day one.",
                        "key_points": ["Clear career progression logic", "Specific engineering challenges at the company", "Immediate contribution capability"],
                        "why_it_works": "Positions the candidate as an asset ready to deliver value immediately.",
                        "common_mistakes": ["Talking only about what the company will give you rather than what you bring to them"],
                        "personalization_tips": "Mention a specific product feature or engineering blog post published by the company.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I follow your engineering tech blog, particularly how your team tackled high-throughput event processing and multi-region data replication. Many organizations talk about microservices, but [Company Name] operates at a scale where latency, fault tolerance, and observability genuinely matter. My background in Go, event-driven pipelines, and relational query tuning directly matches your technical stack. I want to work alongside engineers who treat software architecture with this level of rigor.",
                        "key_points": ["Reference to actual tech stack / engineering blog", "Appreciation for architectural rigor", "Direct skill match"],
                        "why_it_works": "Recruiters love hearing that a candidate reads their technical publications.",
                        "common_mistakes": ["Pretending to understand complex architecture you cannot explain"],
                        "personalization_tips": "Look up their tech stack on GitHub or their career page before the interview.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "I want to work at [Company Name] because of your great reputation and positive work culture. Many seniors from my college joined your company and spoke very well about the training and team support here. I am looking for a stable company where I can learn standard industry practices, work hard on real software projects, and grow over many years.",
                        "key_points": ["Company reputation and senior feedback", "Desire for stability and learning", "Honest long-term commitment"],
                        "why_it_works": "Simple, heartfelt, positive, and demonstrates loyalty.",
                        "common_mistakes": ["Saying 'I need any job urgently'"],
                        "personalization_tips": "Mention if any alumni or known contact recommended the company culture.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "[Company Name] has consistently demonstrated market leadership, ethical business standards, and steady innovation. In assessing my next career step, I sought an organization whose values, client dedication, and long-term vision align with my own professional principles. Your strategic investments in digital transformation and talent development make this the ideal environment for sustained mutual contribution.",
                        "key_points": ["Alignment with corporate values and ethics", "Strategic vision recognition", "Professional commitment"],
                        "why_it_works": "Reflects executive polish and organizational alignment.",
                        "common_mistakes": ["Using excessive flattering superlatives without substance"],
                        "personalization_tips": "Incorporate the company's stated core values (e.g., Integrity, Customer Obsession).",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "During my academic projects, I realized that practical industry exposure is where theoretical concepts truly come alive. [Company Name]'s internship program has a strong reputation for assigning real feature tasks to interns rather than dummy work. I want to spend my internship absorbing your development workflow, contributing tested code, and proving myself as a dependable candidate for a full-time role.",
                        "key_points": ["Eagerness for real project exposure", "Understanding that interns do real work here", "Clear intention to earn a full-time offer"],
                        "why_it_works": "Hiring managers prefer interns who aspire to convert into full-time employees.",
                        "common_mistakes": ["Treating the internship as just a college certificate requirement"],
                        "personalization_tips": "Mention the specific internship duration (e.g., 6-month winter or summer internship).",
                    },
                },
            },
            # Q4 - Behavioral
            {
                "text": "What are your greatest strengths and weaknesses?",
                "slug": "strengths-and-weaknesses",
                "category": "behavioral-teamwork",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "My greatest strength is my consistency in problem-solving and rapid learning. When our project required learning React in two weeks, I systematically followed documentation, built small prototypes, and successfully completed our frontend on time. As for an area of improvement, I sometimes spend too much time trying to solve a bug independently before seeking help. In my college project, I once spent an entire afternoon on a syntax misconfiguration. I realized this was inefficient, so I now follow a personal 45-minute rule: if I am stuck after checking logs and documentation for 45 minutes, I formulate my specific findings and ask a peer or mentor. This has helped me balance independent thinking with team velocity.",
                        "key_points": ["Strength backed by a concrete learning example", "Real weakness that is not a disguised humblebrag", "Concrete corrective action taken (the 45-minute rule)"],
                        "why_it_works": "Admitting an authentic, relatable weakness paired with an active system to manage it demonstrates high emotional intelligence.",
                        "common_mistakes": ["Saying 'I am a perfectionist' or 'I work too hard'", "Claiming to have zero weaknesses", "Naming a catastrophic weakness like 'I can't wake up on time'"],
                        "personalization_tips": "Choose a technical topic you learned quickly as your strength example.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "My core strength is architectural clarity and bridging technical details with business priorities. I ensure that every microservice or feature my team builds has clear documentation, unit tests, and measurable business value. Regarding a weakness, earlier in my career I had difficulty delegating tasks because I wanted to ensure the code was implemented exactly as I envisioned. As I stepped into senior responsibilities, I recognized this caused a bottleneck. I learned to focus on defining clear interface contracts and acceptance criteria, allowing teammates full autonomy while maintaining quality through PR reviews. This has empowered junior engineers while freeing me up for higher-level system design.",
                        "key_points": ["Senior-level strength (business-tech bridge)", "Real leadership weakness (delegation)", "Systemic solution and positive outcome"],
                        "why_it_works": "Shows evolution from an individual contributor into a thoughtful senior engineer.",
                        "common_mistakes": ["Sounding like a micromanager without showing that you fixed it"],
                        "personalization_tips": "Mention your approach to mentoring or PR reviews as part of your delegation solution.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "My key technical strength is systematic root-cause debugging. Rather than making random code changes, I reproduce issues with unit tests and isolate the fault using profilers and logs. A weakness I have actively worked on is over-engineering solutions too early. In the past, I sometimes designed abstractions for future scale that the current requirements didn't warrant. I now strictly adhere to YAGNI (You Aren't Gonna Need It) principles, designing for the current problem while keeping the interfaces modular enough to refactor when real scale demands it.",
                        "key_points": ["Methodical debugging strength", "Over-engineering weakness (very common among engineers)", "Adopting YAGNI and clean architecture principles"],
                        "why_it_works": "Recruiters and engineering managers love hearing that an engineer values simplicity over premature optimization.",
                        "common_mistakes": ["Pretending you never write bugs"],
                        "personalization_tips": "Reference a specific design pattern or refactoring experience.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "My biggest strength is that I am patient and dedicated. When I start a task, I work continuously until it is finished properly. My weakness is public speaking. In my first year of college, I felt nervous presenting in front of the whole class. To improve, I joined our college seminar committee and started giving small 5-minute technical updates. I am much more confident now, though I continue to practice before any presentation.",
                        "key_points": ["Dedication and patience", "Authentic weakness (public speaking nerves)", "Practical steps taken to improve"],
                        "why_it_works": "Extremely relatable, honest, and shows self-awareness.",
                        "common_mistakes": ["Claiming to be perfect at everything"],
                        "personalization_tips": "Mention any club, group discussion, or class presentation you participated in.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "My primary strength is organizational dependability and cross-functional diplomacy. I maintain clear status visibility, anticipate delivery roadblocks, and foster trust across diverse teams. An area I continually refine is managing multiple competing high-priority stakeholder requests. In fast-paced quarters, every stakeholder views their deliverable as urgent. I have instituted structured prioritization matrices based on business impact and agreed-upon SLAs, ensuring clear expectations are set respectfully with all parties.",
                        "key_points": ["Organizational reliability", "Diplomacy and stakeholder communication", "Structured prioritization frameworks"],
                        "why_it_works": "Highlights executive presence and conflict-free priority handling.",
                        "common_mistakes": ["Sounding overly defensive or unyielding"],
                        "personalization_tips": "Mention how you prioritize sprint backlogs or Jira requests.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "My strength is taking thorough notes and absorbing feedback quickly. During my college coursework, I maintained organized technical documentation and adapted quickly to suggestions. My weakness is that when I first encounter a massive legacy codebase, I sometimes feel overwhelmed by how many files exist. I addressed this during my projects by tracing a single user request from the route through the controller down to the database, which helps me understand the overall flow step by step.",
                        "key_points": ["Coachability and fast note-taking", "Initial intimidation by large codebases", "Structured tracing technique to overcome it"],
                        "why_it_works": "Shows the candidate is teachable and develops practical coping strategies.",
                        "common_mistakes": ["Saying you know everything about enterprise codebases"],
                        "personalization_tips": "Explain how you navigate a new repository on GitHub.",
                    },
                },
            },
            # Q5 - Company-Specific (TCS Reported)
            {
                "text": "Are you comfortable working in night shifts or relocating to another city across India?",
                "slug": "comfortable-night-shifts-or-relocation-tcs",
                "category": "work-ethic-relocation",
                "role": None,
                "company": "tcs",  # Reported by candidates for TCS
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "Yes, absolutely. As a fresher starting my career with TCS, I am completely open to relocating to any base location across India based on business requirements. I see relocation as an exciting opportunity to become independent, experience a new city, and work with diverse project teams. Regarding shifts, I understand that TCS supports global enterprise clients across different time zones. I am prepared and comfortable working in rotational shifts or night shifts whenever project deliverables require.",
                        "key_points": ["Clear, confident 'Yes'", "Excitement about relocation as personal growth", "Mature understanding of global client service hours"],
                        "why_it_works": "IT services HR rounds filter heavily for location and shift flexibility. A hesitating answer is a frequent cause of rejection.",
                        "common_mistakes": ["Saying 'I prefer my home city only' or 'My parents might not allow it'", "Putting conditions on your availability during campus hiring"],
                        "personalization_tips": "Mention if you have already stayed in a college hostel away from your hometown, as it confirms your independence.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Yes, I am comfortable with relocation and rotational schedules aligned with project needs. Throughout my career, I have supported production deployments and critical release windows across overlapping US and European client hours. As long as shift rotations are planned with appropriate notice and rest cycles, I am fully adaptable to supporting business continuity.",
                        "key_points": ["Prior experience with global time zones", "Understanding of operational schedules", "Professional confirmation of adaptability"],
                        "why_it_works": "Demonstrates enterprise maturity and operational reliability.",
                        "common_mistakes": ["Demanding permanent remote work if the job description specifies hybrid/on-site"],
                        "personalization_tips": "Mention any previous experience supporting on-call or international sprint schedules.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Yes, I am adaptable to both. In technical roles, critical database migrations, high-impact releases, and infrastructure cutovers often happen during off-peak maintenance hours to avoid user disruption. I am accustomed to being on-call for production incidents and collaborating with distributed teams in different time zones.",
                        "key_points": ["Technical perspective on off-peak maintenance", "On-call readiness", "Distributed collaboration"],
                        "why_it_works": "Shows the candidate understands why off-hour shifts exist in tech operations.",
                        "common_mistakes": ["Treating maintenance hours as unreasonable overtime"],
                        "personalization_tips": "Mention your familiarity with deployment maintenance windows.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "Yes, I am completely ready to relocate to any city in India where TCS has an office. I have no family restrictions. I am also comfortable working in rotational shifts including night shifts. My focus right now is to join TCS, learn well, and do my job responsibly.",
                        "key_points": ["Direct confirmation", "No family or location constraints", "Focus on dedication to work"],
                        "why_it_works": "Leaves zero doubt in the HR interviewer's mind about joining readiness.",
                        "common_mistakes": ["Adding unnecessary 'ifs' and 'buts'"],
                        "personalization_tips": "Speak with a pleasant, confident smile.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Yes, I am fully supportive of relocation and operational shift schedules. Global enterprise delivery requires operational agility and alignment with client operational windows. I maintain personal discipline to ensure consistent high performance across varying schedules and project locations.",
                        "key_points": ["Operational agility", "Commitment to client delivery windows", "Personal discipline"],
                        "why_it_works": "Presents flexibility as a corporate virtue.",
                        "common_mistakes": ["Negotiating location during an initial screening round"],
                        "personalization_tips": "Affirm your readiness for Pan-India deployment.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "Yes, I am ready to relocate to whichever office location the internship or training program is situated at. I am also comfortable with rotational schedules. For me, the top priority is gaining hands-on industry experience at TCS.",
                        "key_points": ["Readiness to travel for internship", "Top priority is learning and performance", "Total flexibility"],
                        "why_it_works": "Assures the hiring coordinator of zero logistical friction.",
                        "common_mistakes": ["Asking if accommodation is provided before answering if you will relocate"],
                        "personalization_tips": "Express eagerness to join their training campus.",
                    },
                },
            },
            # Q6 - Company-Specific (Infosys Reported)
            {
                "text": "What do you know about Infosys and its training program at Mysuru?",
                "slug": "what-do-you-know-about-infosys-mysore-training",
                "category": "career-goals-fit",
                "role": None,
                "company": "infosys",
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "Infosys is a pioneer in India's IT revolution, founded by Mr. Narayana Murthy and his colleagues in 1981, known for ethical governance and enterprise transformation. What excites me most as a graduate is the world-renowned Infosys Global Education Center in Mysuru. It is one of the largest corporate training facilities in the world, providing comprehensive foundation training in software engineering fundamentals, full-stack technologies, databases, and agile delivery methodologies. I know that doing well in the Mysuru training assessments opens opportunities for high-impact project allocations and specialized tracks like digital specialist engineer.",
                        "key_points": ["Founding history and ethics", "Specific details about the Mysuru campus", "Rigorous assessment structure and career pathways"],
                        "why_it_works": "Proves you did your homework on Infosys' flagship entry-level program and respect their training culture.",
                        "common_mistakes": ["Thinking Mysuru is just a regular office building", "Knowing nothing about Narayana Murthy or ethical corporate governance"],
                        "personalization_tips": "Mention that you spoke to college seniors who went through the Mysuru training batches.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Infosys has established itself as a global leader in next-generation digital services and consulting, serving Fortune 500 clients across financial services, retail, and manufacturing. While the Mysuru campus is iconic for training freshers at unprecedented scale, what impresses me as an experienced professional is Infosys' continuous investment in reskilling through platforms like Lex and Wings. The company fosters continuous learning, cloud modernization with Cobalt, and AI adoption with Topaz, which matches my career direction.",
                        "key_points": ["Industry position and digital leadership", "Lex, Wings, Cobalt, and Topaz initiatives", "Continuous reskilling culture"],
                        "why_it_works": "Shows the candidate understands Infosys' modern digital platforms, not just fresher training.",
                        "common_mistakes": ["Speaking only about fresher induction if applying for a lateral role"],
                        "personalization_tips": "Mention Infosys Cobalt (Cloud) or Topaz (AI) depending on your tech track.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Infosys has built engineering capabilities that power mission-critical banking and airline systems worldwide. The Mysuru training program stands out because it emphasizes core computer science foundations—data structures, algorithms, relational database schema design, and secure coding practices—before introducing enterprise frameworks. This foundational rigor ensures engineers write efficient, maintainable code rather than just copying framework snippets. That commitment to engineering basics aligns with how I approach software design.",
                        "key_points": ["Foundational computer science emphasis", "Software craft over superficial framework usage", "Enterprise architecture scale"],
                        "why_it_works": "Validates why Infosys values its rigorous assessment curriculum.",
                        "common_mistakes": ["Dismissing training as basic college revision"],
                        "personalization_tips": "Mention your interest in specific foundation topics like algorithms or database normalization.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "Infosys is one of the biggest and most respected IT companies in India. It was founded in 1981 and is famous for its honest culture. I know about the Mysuru training campus, which is very famous. All new freshers go there to learn programming, databases, and how to work in real projects. I am very excited about the chance to train in Mysuru and work hard to clear the tests with good marks.",
                        "key_points": ["Respected Indian IT pioneer", "Mysuru training for new joiners", "Commitment to clearing training exams"],
                        "why_it_works": "Accurate, respectful, and communicates clear enthusiasm in plain words.",
                        "common_mistakes": ["Confusing Infosys with other IT firms"],
                        "personalization_tips": "Keep your tone enthusiastic and earnest.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Infosys represents the gold standard of corporate governance and talent development in the global technology sector. The Mysuru Global Education Center symbolizes the company's philosophy: that continuous capability building is the primary driver of sustainable client value. By institutionalizing training at that scale, Infosys ensures consistent delivery excellence across its global delivery model. It would be a privilege to represent this brand.",
                        "key_points": ["Corporate governance gold standard", "Capability building driving client value", "Global delivery excellence"],
                        "why_it_works": "Appeals to corporate pride and cultural prestige.",
                        "common_mistakes": ["Overly emotional phrasing without substance"],
                        "personalization_tips": "Mention corporate values like CLIFE (Customer, Leadership, Integrity, Fairness, Excellence).",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "Infosys has an inspiring history, and every student in India dreams of learning at the Mysuru training campus. As an intern, I want to learn their disciplined development processes, observe how large enterprise projects are architected, and build strong professional habits that prepare me for a long career with Infosys.",
                        "key_points": ["Inspiration for students", "Desire to absorb disciplined habits", "Ambition for a long-term career"],
                        "why_it_works": "Shows deep respect and high enthusiasm.",
                        "common_mistakes": ["Viewing the internship as just a summer visit"],
                        "personalization_tips": "Express gratitude for the opportunity to interview.",
                    },
                },
            },
            # Q7 - Company-Specific (Amazon India Reported)
            {
                "text": "Tell me about a time you showed customer obsession and took complete ownership.",
                "slug": "customer-obsession-and-ownership-amazon",
                "category": "behavioral-teamwork",
                "role": "sde-backend",
                "company": "amazon-india",
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "situation": "While building our college fest registration portal, several student users complained that their payment debited but the ticket confirmation page showed an error.",
                        "task": "Even though payments were technically handled by the gateway provider, I took personal ownership of ensuring no student lost money or missed entry.",
                        "action": "I stayed up past midnight to write a reconciliation script that matched webhook transaction logs with our database records, automatically generated the missing tickets, and emailed affected students directly.",
                        "result": "All 43 affected students received their tickets before the morning keynote, and our fest registered a record 1,200 attendees with zero financial discrepancies.",
                        "sample_response": "During our college annual fest, our team built the online registration portal. On the evening before the fest, our payment gateway experienced intermittent webhook timeouts, causing 43 students to have money debited from their UPI accounts without seeing their tickets. Although my formal role was just backend API routing, I refused to say 'it's a gateway issue.' I took ownership, pulled the raw payment gateway transaction logs, wrote a Python reconciliation script that verified successful transactions against our database, and generated the missing QR tickets. I emailed each student personally with their confirmed ticket by 2 AM. All 43 students attended without stress, and our committee received zero complaints at the registration desk.",
                        "key_points": ["Customer Obsession: prioritizing student stress", "Ownership: refusing to say 'not my job'", "Bias for Action: solving it before morning"],
                        "why_it_works": "Directly maps to Amazon Leadership Principles (Customer Obsession, Ownership, Bias for Action) using a real student scenario.",
                        "common_mistakes": ["Saying 'I told them to contact bank customer care'", "Not using Amazon LP vocabulary"],
                        "personalization_tips": "Frame your project story using explicit Leadership Principle keywords.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "situation": "A B2B enterprise client reported that our inventory synchronization API was failing silently during midnight batch runs, risking overselling of high-value SKUs.",
                        "task": "Take end-to-end ownership to protect the client's operational revenue and prevent stock inaccuracies.",
                        "action": "I immediately set up an emergency bridge, traced the silent failure to an unhandled decimal rounding anomaly in bulk currency conversions, shipped a verified patch within 4 hours, and built an automated reconciliation monitor that alerted our internal Slack channel if discrepancies occurred.",
                        "result": "Zero stockouts occurred, the client retained 100% confidence, and our team adopted the reconciliation monitor across all 15 enterprise merchant pipelines.",
                        "sample_response": "At [Company], an enterprise merchant alerted us that inventory numbers for fast-moving items were drifting out of sync during midnight synchronization batches. Recognizing the immediate risk to their customer fulfillment, I took complete ownership. I initiated a root-cause investigation that identified an unhandled edge case in decimal floating-point conversions during multi-currency updates. After writing unit tests and shipping the hotfix within 4 hours, I didn't stop there—I built an automated telemetry heartbeat that verifies inventory parity every hour and alerts engineering before a merchant ever notices a discrepancy. The client had zero order cancellations, and this heartbeat is now standard across our platform.",
                        "key_points": ["Customer Obsession over merchant business risk", "Deep Dive into root cause", "Invent and Simplify with automated monitoring"],
                        "why_it_works": "Shows high standards, long-term thinking, and permanent prevention.",
                        "common_mistakes": ["Stopping at the hotfix without creating preventative monitoring"],
                        "personalization_tips": "Mention the specific metrics and alerting systems you implemented.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "situation": "Our payment service was encountering a 0.2% p99 latency spike that caused sporadic checkout timeouts for mobile app users on poor network connections.",
                        "task": "Deep dive into network tracing and optimize the connection lifecycle on behalf of customer checkout completion.",
                        "action": "I analyzed distributed traces in Jaeger, discovered TCP handshake renegotiations on every HTTP request, and refactored the connection client to use persistent HTTP/2 keep-alive connection pools with tuned socket timeouts.",
                        "result": "p99 checkout latency dropped by 280ms, eliminating checkout drops for mobile customers on 3G/4G connections.",
                        "sample_response": "When analyzing our mobile checkout funnels, I noticed a 0.2% drop-off rate among users on 3G/4G mobile connections due to p99 latency timeouts. Rather than writing it off as bad cell reception, I took ownership of the customer experience. I inspected distributed Jaeger traces and found that our mobile gateway was performing full TLS/TCP renegotiations on sequential requests. I refactored the client to enforce HTTP/2 connection pooling with aggressive keep-alive tuning. This eliminated 280ms of latency overhead per transaction, driving the checkout success rate to 99.94%.",
                        "key_points": ["Frugality and Customer Obsession", "Deep Dive into distributed network traces", "Measurable latency reduction"],
                        "why_it_works": "Demonstrates that technical excellence exists to serve user experience.",
                        "common_mistakes": ["Using tech buzzwords without connecting them back to user checkout conversion"],
                        "personalization_tips": "Adapt to any database, network, or caching optimization you performed.",
                    },
                    AnswerProfile.SIMPLE: {
                        "situation": "A customer who bought a product on our college marketplace website called late in the evening saying they had an urgent issue.",
                        "task": "I wanted to make sure they did not feel abandoned or frustrated.",
                        "action": "Even though my working hours were over, I logged in, checked the order record, found that their download link was blocked by an ad-blocker, and sent them the direct files with simple instructions.",
                        "result": "The customer was very happy and wrote a positive review for our college platform.",
                        "sample_response": "In our college project, we ran a small campus marketplace. One evening, a student messaged saying they urgently needed the study material they purchased, but the download link was not working. Even though it was late at night, I took responsibility. I checked the server logs, saw that their browser ad-blocker had blocked the popup, and immediately emailed them the file directly along with clear steps. They were relieved and thanked us for the fast support.",
                        "key_points": ["Caring about the user", "Not clock-watching when a customer needs help", "Simple, effective resolution"],
                        "why_it_works": "Authentic example of everyday customer obsession.",
                        "common_mistakes": ["Claiming you solved Amazon's retail issues as a student"],
                        "personalization_tips": "Keep it genuine and grounded in your own experience.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "situation": "A major customer integration was at risk due to unexpected API contract changes from an upstream partner service.",
                        "task": "Protect the client relationship and insulate their operations from upstream volatility.",
                        "action": "I proactively convened our engineering and solutions teams, authored a backward-compatible adapter layer, and provided the client's technical director with daily transparent milestone briefings.",
                        "result": "The client transitioned seamlessly without a single minute of API downtime, later renewing their annual enterprise subscription.",
                        "sample_response": "When an upstream service modification threatened to disrupt a key enterprise customer's workflow, I took proactive ownership. I recognized that explaining third-party culpability would not protect our customer's business. I designed an abstraction adapter to absorb the contract changes internally and personally scheduled daily progress checkpoints with their technical director. We delivered the transition with zero service interruption, cementing long-term client trust.",
                        "key_points": ["Refusal to pass blame to third parties", "Proactive customer communication", "Enterprise retention outcome"],
                        "why_it_works": "Demonstrates executive maturity and true business ownership.",
                        "common_mistakes": ["Blaming external vendors"],
                        "personalization_tips": "Highlight how you protected client trust during an outage.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "situation": "During my internship, a customer support ticket was bouncing between teams because nobody was sure who owned the legacy reporting module.",
                        "task": "Take ownership to ensure the customer was not left waiting in a ticket queue.",
                        "action": "As an intern, I asked permission to investigate the ticket. I stepped through the code, found the missing data field, verified the fix with my team lead, and replied to the customer support team with the resolution.",
                        "result": "The ticket was resolved in under two hours after being stuck for three days.",
                        "sample_response": "During my summer internship, I noticed an escalated support ticket where a user was unable to generate an end-of-month invoice. The ticket was being passed between two teams because the module was older. Rather than ignoring it because I was just an intern, I took ownership. I reviewed the error stack trace, identified a missing column mapping in the SQL query, tested the fix in our staging environment, and had my mentor review the patch. The invoice was generated and delivered in two hours, ending the customer's delay.",
                        "key_points": ["Stepping outside the intern bubble", "Ownership instead of bystander apathy", "Mentored execution"],
                        "why_it_works": "Recruiters love seeing junior candidates take initiative rather than wait to be told what to do.",
                        "common_mistakes": ["Boasting that the seniors were incompetent"],
                        "personalization_tips": "Mention the ticketing system (e.g., Jira, Zendesk) your team used.",
                    },
                },
            },
            # Q8 - Technical
            {
                "text": "How do you explain a complex technical concept to a non-technical stakeholder or client?",
                "slug": "explaining-complex-technical-concept-to-non-technical-person",
                "category": "technical-problem-solving",
                "role": "full-stack-engineer",
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "I rely on real-world analogies, visual diagrams, and focusing on 'what it means for the user' rather than internal code mechanics. For instance, when explaining caching to non-technical judges during our hackathon, I didn't talk about Redis keys or eviction algorithms. I compared caching to a chef keeping frequently used spices on the front counter instead of walking to the back storeroom for every dish. The judges immediately grasped why it makes websites faster. I always check for understanding by asking friendly questions, rather than using complex jargon.",
                        "key_points": ["Use of everyday physical analogies", "Focus on business/user outcomes", "Checking for understanding"],
                        "why_it_works": "Shows empathy and communication awareness. Great engineers are great translators.",
                        "common_mistakes": ["Using acronyms and assuming the listener understands", "Getting annoyed when someone asks basic questions"],
                        "personalization_tips": "Mention an analogy you personally created for a project.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "My approach is grounded in business impact, risk, and user experience. When talking to product managers or executive sponsors, I avoid implementation specifics like database sharding or thread concurrency unless requested. Instead, I frame the conversation around outcomes: response time, cost efficiency, reliability, and user retention. I use simple flowcharts to illustrate the user journey and provide concrete options: 'Option A is faster to build but will need refactoring at 10,000 users; Option B takes one week longer but supports our full yearly growth.' This empowers stakeholders to make informed business decisions.",
                        "key_points": ["Framing around business trade-offs", "Visual user-flow diagrams", "Giving clear decision options (time vs scale)"],
                        "why_it_works": "Treats stakeholders as decision-making partners rather than audiences to be lectured.",
                        "common_mistakes": ["Treating non-technical colleagues with condescension"],
                        "personalization_tips": "Mention a time you presented technical trade-offs to a product manager.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I use progressive disclosure of technical depth. I start at the highest abstraction layer: the problem statement and the business impact. If the stakeholder asks follow-up questions, I drill down one layer at a time—from architectural component, to data flow, to specific protocol. I anchor technical choices to measurable metrics like latency, error rates, and infrastructure cost. This keeps conversations productive without overwhelming the listener.",
                        "key_points": ["Progressive disclosure framework", "Measurable engineering-to-business metrics", "Listening for stakeholder cues"],
                        "why_it_works": "Systematic approach that works equally well with CEOs and QA testers.",
                        "common_mistakes": ["Dumping technical specifications unprompted"],
                        "personalization_tips": "Reference your favorite diagramming tool (e.g., Mermaid, Lucidchart, Miro).",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "I always use simple words and avoid technical terms like 'APIs' or 'microservices.' Instead, I explain what the software is doing for the user. For example, if I am explaining an API, I say it is like a waiter in a restaurant who takes your order from the table to the kitchen and brings your food back. I also ask if my explanation is clear, and I listen carefully if they have any confusion.",
                        "key_points": ["No buzzwords", "Simple restaurant analogy", "Patience and checking for clarity"],
                        "why_it_works": "Clear, friendly, and practical.",
                        "common_mistakes": ["Using English that is too complex"],
                        "personalization_tips": "Practice your explanation out loud.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Effective stakeholder communication requires translating engineering decisions into financial, operational, and customer experience metrics. I present technical architecture through the lens of business value, risk mitigation, and compliance. By aligning engineering roadmaps with corporate strategic goals, I build trust with executive sponsors and ensure transparency across departments.",
                        "key_points": ["Translating engineering into ROI and risk", "Strategic alignment", "Building trust across business units"],
                        "why_it_works": "Exhibits leadership communication skills.",
                        "common_mistakes": ["Forgetting that software exists to drive business value"],
                        "personalization_tips": "Mention how you report sprint milestones to business stakeholders.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "In college, our project mentor was from a non-CS department, so we had to explain our technical architecture simply. I drew simple block diagrams on a whiteboard showing user input, processing, and output. I learned that using everyday examples makes people comfortable asking questions, which helped us get great feedback on our project design.",
                        "key_points": ["Whiteboard diagrams", "Input-process-output simplicity", "Creating a comfortable environment for questions"],
                        "why_it_works": "Shows humility and effective visual communication.",
                        "common_mistakes": ["Pretending you never have to explain your work"],
                        "personalization_tips": "Mention your college seminar or project viva experience.",
                    },
                },
            },
            # Q9 - Swiggy Reported
            {
                "text": "How do you handle rapid changes in priority or sudden requirement shifts?",
                "slug": "handling-rapid-priority-changes-swiggy",
                "category": "conflict-failure",
                "role": "frontend-developer",
                "company": "swiggy",
                "is_star_method": False,
                "is_featured": False,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "I stay flexible and keep an open mindset. During our final year project, we planned a complex biometric attendance feature, but one month before submission our university mandated a web-based QR system instead. Rather than getting frustrated, our team immediately held a 30-minute regroup meeting, listed the reusable parts of our database, and adjusted our sprint tasks. I learned that requirements change often in response to user needs, and the best approach is to adapt quickly, maintain clean modular code, and keep communication clear.",
                        "key_points": ["Agile mindset", "Regrouping quickly without panic", "Reusing modular components"],
                        "why_it_works": "Demonstrates adaptability, which fast-paced consumer tech firms like Swiggy prioritize heavily.",
                        "common_mistakes": ["Expressing anger or annoyance at changing requirements"],
                        "personalization_tips": "Use an example from college hackathons or sports if technical examples are limited.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "In fast-paced product environments, priority shifts are a sign of responsiveness to market conditions. When priorities shift, my first step is impact analysis: I assess the current sprint backlog, identify dependencies, and communicate trade-offs clearly to the product manager: 'If we pivot to feature X today, feature Y will shift to the next cycle.' I write modular code with well-defined interfaces so components can be decoupled or repurposed easily without rewriting from scratch.",
                        "key_points": ["Seeing pivots as responsiveness rather than chaos", "Clear trade-off communication", "Modular architecture reducing rework"],
                        "why_it_works": "Shows the candidate protects team focus while accommodating business needs.",
                        "common_mistakes": ["Accepting changes blindly without communicating delivery trade-offs"],
                        "personalization_tips": "Reference how you manage sprint backlog tickets in Jira.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I design software architecture defensively using component isolation, feature flags, and clear domain boundaries. When business priorities change abruptly, feature flags allow us to hide or enable incomplete modules in production without blocking release cycles. By separating domain logic from external interfaces, our engineering team can swap API contracts or UI flows with minimal regression risk.",
                        "key_points": ["Feature flags for safe continuous delivery", "Domain-driven isolation", "Defensive architectural design"],
                        "why_it_works": "Connects product agility directly to engineering patterns.",
                        "common_mistakes": ["Complaining about lack of static specifications"],
                        "personalization_tips": "Mention LaunchDarkly or custom environment feature toggles.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "I do not panic when plans change. In college projects and daily life, things do not always go as expected. When my team lead gives a new priority, I listen carefully, take notes on what is needed first, and organize my work accordingly. I believe staying calm and helping teammates is the most important thing.",
                        "key_points": ["Calm attitude", "Active listening and note taking", "Team support"],
                        "why_it_works": "Gives reassurance of emotional stability under pressure.",
                        "common_mistakes": ["Showing frustration"],
                        "personalization_tips": "Keep your tone warm and supportive.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Agility is central to organizational competitiveness. When strategic priorities shift, I ensure orderly realignment by updating delivery timelines, revising risk registers, and ensuring engineering resources are deployed efficiently. Clear stakeholder communication during transitions prevents wasted effort and preserves team morale.",
                        "key_points": ["Strategic agility", "Resource realignment", "Maintaining team morale"],
                        "why_it_works": "Exhibits leadership calmness during corporate pivots.",
                        "common_mistakes": ["Sounding bureaucratic"],
                        "personalization_tips": "Mention stakeholder management during a reorganization.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "During my internship, a feature I was building was put on hold because a critical payment partner changed their API. My mentor told me to switch to writing automated tests for another module. I adapted immediately, did not feel discouraged, and took it as a great opportunity to learn our testing framework. That flexibility was appreciated by my team.",
                        "key_points": ["No ego about paused work", "Embracing new tasks enthusiastically", "Learning mind"],
                        "why_it_works": "Demonstrates coachability and maturity uncommon in junior developers.",
                        "common_mistakes": ["Pouting or complaining that work was 'wasted'"],
                        "personalization_tips": "Mention the testing framework (Jest, PyTest, JUnit) you practiced.",
                    },
                },
            },
            # Q10 - Behavioral / Teamwork
            {
                "text": "Tell me about a time you had a disagreement with a team member and how you resolved it.",
                "slug": "disagreement-with-team-member-resolution",
                "category": "conflict-failure",
                "role": None,
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "situation": "In our third-year database project, my teammate wanted to store all user images directly as binary BLOBs in MySQL, whereas I believed we should store images in cloud storage and keep only URLs in the database.",
                        "task": "Resolve the architectural disagreement without hurting our friendship or delaying the project deadline.",
                        "action": "Instead of arguing, I created a small benchmark test. I loaded 50 sample images into MySQL and showed how query response times slowed down significantly compared to filesystem URL references. We reviewed the numbers together calmly.",
                        "result": "My teammate agreed immediately once they saw the performance data. We used cloud storage, completed the project with sub-second response times, and remained great friends.",
                        "sample_response": "During our college database project, my teammate and I disagreed on how to handle user profile images. They wanted to store raw images directly as BLOBs in MySQL, while I proposed storing image files in cloud storage and referencing URLs in the database. Instead of making it personal, I suggested we run a quick 15-minute benchmark. I populated a test database with 50 images and showed the database memory spike and slow query retrieval. Once we looked at the data together, my teammate agreed that URL storage was much more scalable. We implemented the URL approach and our project received top marks for speed.",
                        "key_points": ["Focusing on data/benchmarks rather than opinions", "Depersonalizing the disagreement", "Preserving professional relationship"],
                        "why_it_works": "Proves the candidate relies on evidence, benchmarks, and respectful collaboration to solve technical disputes.",
                        "common_mistakes": ["Saying 'I told them they were wrong and proved it'", "Claiming you have never had a disagreement with anyone"],
                        "personalization_tips": "Pick any real technical debate (SQL vs NoSQL, framework choices, CSS vs Tailwind).",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "situation": "A frontend engineer and I had conflicting views on whether state filtering should be handled server-side via SQL query parameters or client-side in React.",
                        "task": "Align on an architecture that delivered maximum user responsiveness while minimizing database server load.",
                        "action": "I scheduled a 20-minute design review where we mapped out the expected dataset size. For small lists under 50 records, client-side filtering was instantaneous; for large datasets, server-side pagination with indexed queries was essential. We agreed on a hybrid approach with clear payload thresholds.",
                        "result": "The feature rolled out seamlessly, API response remained under 60ms, and our collaboration established a reusable filtering convention for future sprint epics.",
                        "sample_response": "On our analytics dashboard, a frontend teammate and I disagreed on whether data filtering should be computed client-side or through backend endpoints. Rather than engaging in long Slack debates, I initiated a quick whiteboard session. We mapped our user metrics and discovered that while small user preference lists performed best client-side, transaction logs exceeded 50,000 rows and choked browser memory. We agreed on a structured contract: client-side for metadata, server-side pagination for transaction logs. The solution achieved 50ms latency, and we codified this contract into our team's architectural guidelines.",
                        "key_points": ["Taking discussions to whiteboards/meetings quickly", "Evaluating user constraints and dataset sizes", "Creating permanent standards from disputes"],
                        "why_it_works": "Shows mature engineering leadership and consensus building.",
                        "common_mistakes": ["Refusing to compromise on engineering dogmatism"],
                        "personalization_tips": "Mention your team's code review or RFC process.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "situation": "During a microservice split, another backend engineer advocated for synchronous REST calls between order and inventory services, while I championed an asynchronous message bus.",
                        "task": "Demonstrate the operational risks of synchronous cascading failures without stalling development momentum.",
                        "action": "I sketched a failure scenario diagram illustrating how a temporary inventory timeout would cascade into 500 errors on our primary checkout API. I built an MVP prototype using RabbitMQ to demonstrate eventual consistency with dead-letter queues.",
                        "result": "The team adopted the asynchronous event-driven pattern, which protected checkout availability during a subsequent third-party inventory outage.",
                        "sample_response": "During the architecture phase of our checkout pipeline, a peer proposed synchronous HTTP communication between our order and inventory services. I was concerned about tight coupling and cascading timeouts during network blips. I modeled a failure cascade on the whiteboard and implemented a small Proof of Concept with RabbitMQ showing asynchronous order reservation with dead-letter retries. The team adopted the event-driven approach, which proved invaluable when an inventory vendor outage occurred two months later with zero loss of customer orders.",
                        "key_points": ["Architectural risk modeling", "Building small POCs instead of theorizing", "Preventing cascading system outages"],
                        "why_it_works": "Shows deep technical foresight and constructive persuasion.",
                        "common_mistakes": ["Ignoring business delivery timelines for technical purism"],
                        "personalization_tips": "Mention Kafka, SQS, or RabbitMQ.",
                    },
                    AnswerProfile.SIMPLE: {
                        "situation": "My project partner wanted to use a new framework that neither of us had used before, but our submission date was only three weeks away.",
                        "task": "Convince them to stick with what we knew well so we could submit on time.",
                        "action": "I listened to their points first. Then I politely explained that learning a new framework while writing code might cause bugs we cannot fix before the deadline. I suggested we build the core project with Python, and we could experiment with the new tool after submission.",
                        "result": "They agreed. We completed the project peacefully and tested everything properly.",
                        "sample_response": "In our college project, my teammate wanted to use a completely new frontend framework three weeks before the final presentation. I listened patiently to why they liked it. Then I gently explained that learning a new framework under time pressure might lead to errors we couldn't resolve in time. I suggested we stick with the tools we knew well for the exam, and we could learn the new tool together during vacations. They understood, and we submitted a bug-free project on time.",
                        "key_points": ["Listening before speaking", "Gentle, polite reasoning", "Offering an alternative win-win plan"],
                        "why_it_works": "Demonstrates emotional maturity, patience, and genuine collegiality.",
                        "common_mistakes": ["Interrupting or mocking the other person's idea"],
                        "personalization_tips": "Speak with a friendly, respectful tone.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "situation": "A disagreement arose between engineering and product management regarding the inclusion of technical debt refactoring in an upcoming customer-committed sprint.",
                        "task": "Align engineering health with commercial commitments.",
                        "action": "I quantified the technical debt in terms of incident downtime and developer velocity, proposing an 80/20 sprint allocation where 80% was dedicated to committed features and 20% to stabilizing the underlying query performance.",
                        "result": "Both the product VP and engineering lead endorsed the framework, which reduced sprint rollover rates by 25%.",
                        "sample_response": "When product leadership and our engineering team clashed over technical debt allocation versus customer commitments, I facilitated an objective compromise. I translated technical debt into measurable business metrics: showing how slow queries increased infrastructure costs and delayed future feature velocity. I proposed an 80/20 sprint capacity model dedicated to customer deliverables and structural stability respectively. This balanced framework established predictability and trust between both departments.",
                        "key_points": ["Quantifying technical debt as commercial risk", "Capacity allocation compromise", "Long-term departmental trust"],
                        "why_it_works": "Demonstrates cross-functional business acumen.",
                        "common_mistakes": ["Viewing product managers as adversaries"],
                        "personalization_tips": "Mention sprint planning and capacity estimation.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "situation": "During my internship, another intern and I had different ideas about the folder organization for our shared component library.",
                        "task": "Agree on a clean structure without wasting time arguing.",
                        "action": "We reviewed the official style guide recommended by the framework documentation and asked our senior mentor for their preference during the morning standup.",
                        "result": "We adopted the industry-standard structure, finished the component library ahead of schedule, and documented it in the README.",
                        "sample_response": "While building a shared UI component library during my internship, another intern and I had different ideas about folder hierarchy. Rather than going back and forth, we agreed to check the official documentation best practices and consulted our mentor for two minutes after standup. Our mentor pointed us to the company's internal styling guide. Following standard documentation saved us time and ensured our code matched company standards.",
                        "key_points": ["Deferring to industry documentation", "Seeking brief mentor validation", "Quick resolution"],
                        "why_it_works": "Shows good sense, reliance on established standards, and no ego.",
                        "common_mistakes": ["Wasting hours arguing over trivial styling preferences"],
                        "personalization_tips": "Mention following ESLint or Prettier conventions.",
                    },
                },
            },
            # Q11 - Wipro Reported
            {
                "text": "Where do you see yourself in 3 to 5 years?",
                "slug": "where-do-you-see-yourself-in-3-to-5-years",
                "category": "career-goals-fit",
                "role": None,
                "company": "wipro",
                "is_star_method": False,
                "is_featured": False,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "Over the next 3 to 5 years, I envision myself growing from an entry-level associate engineer into a reliable module lead who can take complete technical ownership of complex components. In the first year, my goal is to master company coding standards, contribute bug-free production code, and earn certifications in cloud platforms like AWS or Azure. By year three, I want to mentor newer joiners, participate in system design discussions, and contribute directly to client satisfaction. Long term, I want to be recognized within Wipro as a dependable engineer who understands both deep technical architecture and business delivery.",
                        "key_points": ["Realistic step-by-step career progression", "Specific learning goals (cloud certifications, code mastery)", "Desire to mentor and lead modules within the company"],
                        "why_it_works": "Shows loyalty, ambition grounded in reality, and alignment with service company promotion cycles.",
                        "common_mistakes": ["Saying 'I want to be CEO' or 'I want to start my own company'", "Saying 'I want to do MS abroad in 2 years'"],
                        "personalization_tips": "Mention the specific technical domain (cloud, backend, data) you want to certify in.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "In 3 to 5 years, I see myself operating as a Senior Software Engineer or Technical Architect, leading the technical direction of distributed enterprise platforms. I want to drive architectural decisions, establish resilient CI/CD and observability standards, and help scale teams. I also intend to sharpen my domain expertise in financial tech and cloud-native solutions, while remaining hands-on with system design and high-impact code reviews.",
                        "key_points": ["Technical leadership and architectural stewardship", "Hands-on engineering commitment", "Domain specialization"],
                        "why_it_works": "Shows long-term career intentionality without moving prematurely away from engineering depth.",
                        "common_mistakes": ["Saying you want to leave technical work entirely unless applying for pure management"],
                        "personalization_tips": "Align with the career ladder titles of the hiring company.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "My 5-year vision is to grow into a Staff Engineer or Principal Architect, specializing in high-throughput distributed systems and data engineering. I plan to publish engineering whitepapers, contribute to company open-source initiatives, and design systems that scale effortlessly to millions of concurrent users. I want to be the go-to technical expert whom engineering teams consult for thorny performance and reliability challenges.",
                        "key_points": ["Individual Contributor (IC) technical ladder focus", "Open-source and thought leadership", "System reliability mastery"],
                        "why_it_works": "Inspiring vision for candidates on the individual contributor technical track.",
                        "common_mistakes": ["Lacking clarity on what a staff engineer does"],
                        "personalization_tips": "Mention distributed systems topics like consensus protocols or distributed caches.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "In 3 to 5 years, I want to be an experienced and trusted software engineer in this company. I want to learn all the technologies needed for my role, work on important client projects, and be known as someone my team can always rely on. I also look forward to helping new graduates who join after me.",
                        "key_points": ["Trustworthy team member", "Steadfast learning", "Helping future juniors"],
                        "why_it_works": "Honest, reliable, and humble.",
                        "common_mistakes": ["Saying you have no plans"],
                        "personalization_tips": "Speak with genuine sincerity.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Over the next 5 years, my objective is to achieve substantial professional growth by delivering strategic technology initiatives and expanding leadership responsibilities. I aim to manage end-to-end delivery for key enterprise accounts, optimize operational processes, and cultivate high-performing engineering teams aligned with organizational goals.",
                        "key_points": ["Strategic technology delivery", "Account responsibility", "People and process optimization"],
                        "why_it_works": "Reflects managerial capability and institutional loyalty.",
                        "common_mistakes": ["Overpromising rapid promotion timelines"],
                        "personalization_tips": "Highlight your interest in project management frameworks like PMP or Agile Scrum.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "In 3 to 5 years, I see myself as a seasoned software engineer who has grown through the company's ranks from an intern into a core developer. I want to have several successful production releases under my belt and be someone who actively guides new interns during their transition into the industry.",
                        "key_points": ["Intern-to-core engineer journey", "Solid production track record", "Giving back through mentoring"],
                        "why_it_works": "Recruiters respect students who plan on building longevity with their first firm.",
                        "common_mistakes": ["Treating the current company as a temporary stepping stone"],
                        "personalization_tips": "Express gratitude for starting your career here.",
                    },
                },
            },
            # Q12 - Zoho Reported
            {
                "text": "Why do you want to join Zoho, and how do you align with our build-from-scratch culture?",
                "slug": "why-zoho-and-build-from-scratch-culture",
                "category": "career-goals-fit",
                "role": "sde-backend",
                "company": "zoho",
                "is_star_method": False,
                "is_featured": False,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "Zoho's engineering philosophy is unique in the global software industry: bootstrapped, profitable, customer-centric, and dedicated to building deep technology from scratch—from data centers and programming frameworks to comprehensive SaaS suites. I admire that Zoho does not rely on hype or external venture capital, but focuses on deep engineering fundamentals. In my college learning, I enjoyed understanding how things work under the hood rather than just importing black-box libraries. I want to work where engineering patience, fundamental problem-solving, and long-term craftsmanship are celebrated.",
                        "key_points": ["Deep understanding of Zoho's bootstrapped DNA", "Appreciation for in-house engineering vs external black boxes", "Focus on patience and craftsmanship"],
                        "why_it_works": "Zoho interviewers look for candidates who genuinely respect their self-reliant engineering philosophy.",
                        "common_mistakes": ["Saying 'Zoho is an MNC with great perks'", "Not knowing Zoho is headquartered in Chennai/Tenkasi and bootstrapped"],
                        "personalization_tips": "Mention specific Zoho products you have used (Zoho Mail, Zoho CRM, Zoho Desk, Cliq).",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "What attracts me to Zoho is your contrarian engineering ethos. While most tech companies outsource cloud infrastructure to hyperscalers, Zoho runs its own private data centers, custom hardware orchestration, and homegrown software stack. As an experienced engineer, I know that true mastery comes from solving problems at the foundational layer. I want to build systems with high computational efficiency and low operational costs, contributing to Zoho's long-term product ecosystem.",
                        "key_points": ["Private cloud infrastructure appreciation", "Computational efficiency over cloud spend waste", "Long-term product commitment"],
                        "why_it_works": "Shows deep technical alignment with Zoho's unique infrastructural decisions.",
                        "common_mistakes": ["Suggesting Zoho should just move everything to AWS"],
                        "personalization_tips": "Mention low-level performance tuning or self-hosted systems you have configured.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I deeply respect Zoho's commitment to building proprietary technology rather than gluing together third-party managed services. When you control the full technology vertical—from network transit to storage engines—you can optimize latency and reliability to an extent that public cloud abstractions cannot match. My technical inclination has always been toward understanding operating system calls, memory management, and database query engines from first principles. Zoho is the premier Indian engineering company where this depth is actively practiced.",
                        "key_points": ["Full-stack vertical integration", "First-principles engineering", "Operating system and database internals"],
                        "why_it_works": "Speaks directly to Zoho's pride in deep computer science rigor.",
                        "common_mistakes": ["Relying exclusively on high-level frameworks without knowing core language mechanics"],
                        "personalization_tips": "Highlight your proficiency in C, Java, or fundamental algorithms.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "I want to join Zoho because it is an Indian company that builds world-class software used across the entire world. I really respect that Zoho creates its own tools from scratch and supports offices in rural places like Tenkasi. I love coding and understanding how software works from basics. I want to work here for a long time and learn from great engineers.",
                        "key_points": ["Pride in world-class Indian product", "Respect for rural development (Tenkasi)", "Focus on basics and long-term loyalty"],
                        "why_it_works": "Genuine, warm, and hits the core cultural notes Zoho values.",
                        "common_mistakes": ["Sounding like you are using Zoho as a stepping stone to Silicon Valley firms"],
                        "personalization_tips": "Mention your willingness to work at Chennai or Tenkasi campuses.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Zoho represents an extraordinary model of corporate sustainability, patient capital, and product excellence. Without the pressures of quarterly venture earnings calls, Zoho builds products for decades, investing deeply in talent through Zoho Schools of Learning and technological self-reliance. My career values center on long-term value creation, ethical business conduct, and deep technical substance, making Zoho my ideal professional home.",
                        "key_points": ["Patient capital and corporate sustainability", "Zoho Schools of Learning model", "Ethical long-term value creation"],
                        "why_it_works": "Demonstrates admiration for the broader socioeconomic vision of Zoho's founders.",
                        "common_mistakes": ["Using generic Silicon Valley corporate buzzwords"],
                        "personalization_tips": "Reference Sridhar Vembu's philosophy on product craftsmanship.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "I want to intern at Zoho because students learn more here about fundamental programming than anywhere else. While other internships might assign basic API integration, Zoho teaches interns how algorithms, database engines, and networking actually function under the surface. I want to build that rock-solid foundation early in my career.",
                        "key_points": ["Desire for fundamental learning over superficial tools", "Strong foundation early in career", "Curiosity about inner mechanics"],
                        "why_it_works": "Highlights intellectual curiosity, which Zoho values above all else.",
                        "common_mistakes": ["Focusing on stipend instead of learning depth"],
                        "personalization_tips": "Mention any personal project you built without relying on heavy external libraries.",
                    },
                },
            },
            # Q13 - Data Analyst / BI
            {
                "text": "Walk me through how you clean, validate, and extract actionable insights from messy data.",
                "slug": "clean-validate-extract-insights-from-messy-data",
                "category": "technical-problem-solving",
                "role": "data-analyst",
                "company": None,
                "is_star_method": False,
                "is_featured": False,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "In our academic analytics project analyzing Indian e-commerce consumer behavior, the raw dataset had over 15% missing entries, inconsistent date formatting, and duplicate user records. I used Python pandas to inspect null values, resolved duplicates by grouping on user ID and timestamp, and imputed missing price values using category medians rather than means to prevent skew from outliers. After cleaning, I created a Tableau dashboard showing that mobile checkout drop-offs spiked between 8 PM and 10 PM. I recommended that the marketing team schedule push notifications at 7 PM, resulting in higher conversion. I learned that data is only valuable when translated into clear actions.",
                        "key_points": ["Concrete cleaning steps (null imputation, date normalization, median vs mean)", "Tooling (Pandas, Tableau, SQL)", "Actionable business recommendation outcome"],
                        "why_it_works": "Proves the candidate does not just run code, but thinks about what the numbers mean for business operators.",
                        "common_mistakes": ["Saying 'I just dropped all null values' without explanation", "Ignoring the business insight component"],
                        "personalization_tips": "Mention your favorite EDA libraries (Pandas, NumPy, Seaborn) and visualization tool.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "My data pipeline follows a structured three-pillar process: data profiling, integrity validation, and business hypothesis testing. I start by writing automated Great Expectations validation suites that flag schema drift, null threshold breaches, and type anomalies before data lands in our analytics warehouse. During exploratory analysis, I pair statistical distributions with business domain checks—ensuring metrics like Gross Merchandise Value or Customer Acquisition Cost reconcile with finance records. I then distill findings into executive summary dashboards with clear 'So What?' callouts that drive leadership decisions.",
                        "key_points": ["Automated validation frameworks (Great Expectations, dbt)", "Reconciliation with business finance truths", "Executive communication with 'So What?' takeaways"],
                        "why_it_works": "Shows enterprise rigor, automated quality control, and executive translation capability.",
                        "common_mistakes": ["Treating data analysis as purely generating charts without business verification"],
                        "personalization_tips": "Mention dbt or warehouse platforms like Snowflake or BigQuery.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I approach data cleanliness through automated ETL pipelines with idempotent transformations. When dealing with high-volume transactional streams, I validate incoming JSON payloads using schema validation contracts, log anomalies into dead-letter sinks for auditing, and perform windowed deduplication in SQL. I use statistical anomaly detection—such as z-scores and interquartile range (IQR) fencing—to isolate genuine data corruption from legitimate market volatility. This guarantees high data fidelity for downstream machine learning models and BI dashboards.",
                        "key_points": ["Idempotent transformations and dead-letter sinks", "IQR and statistical outlier detection", "Preserving downstream ML data integrity"],
                        "why_it_works": "Demonstrates high engineering hygiene and statistical rigor.",
                        "common_mistakes": ["Conflating outliers with corrupted data without statistical testing"],
                        "personalization_tips": "Reference SQL window functions and statistical techniques.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "When I receive messy data, the first thing I do is check for missing numbers, spelling mistakes, and duplicate rows. For example, in college I analyzed student exam data. Some names were written in capital letters, some in small letters, and some dates were wrong. I used Excel and Python to fix the text, remove repeated rows, and calculate accurate averages. Then I made a simple chart showing which subjects needed extra tutoring. The teachers found it very helpful.",
                        "key_points": ["Checking missing values and duplicates", "Standardizing text and dates", "Simple chart with clear recommendation"],
                        "why_it_works": "Direct, easy to follow, and demonstrates practical utility.",
                        "common_mistakes": ["Trying to sound overly mathematical without explaining clearly"],
                        "personalization_tips": "Mention tools you are confident with, such as Excel and basic Python.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Data integrity is the bedrock of strategic enterprise governance. I enforce data governance standards that ensure single-source-of-truth accuracy across departmental reports. By collaborating with business stakeholders, I establish clear KPI definitions—eliminating discrepancies between sales and accounting. My objective is delivering transparent, auditable business intelligence that executives can stake critical investment decisions upon.",
                        "key_points": ["Single source of truth governance", "Standardizing cross-department KPI definitions", "Auditable decision support"],
                        "why_it_works": "Addresses the real-world pain point of conflicting business spreadsheets.",
                        "common_mistakes": ["Ignoring governance and compliance aspects"],
                        "personalization_tips": "Mention data governance frameworks and KPI dictionaries.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "During my college coursework, I practiced data cleaning on Kaggle datasets using Python. I learned how dangerous it is to simply delete rows with missing values, because you lose valuable context. Instead, I learned how to inspect distributions, handle outliers carefully, and create clear bar charts that anyone can understand. I am excited to apply these skills to real business data in this internship.",
                        "key_points": ["Kaggle hands-on practice", "Understanding risks of dropping data blindly", "Clear visualization for stakeholders"],
                        "why_it_works": "Demonstrates careful analytical habits and genuine interest in the discipline.",
                        "common_mistakes": ["Claiming you have solved million-dollar corporate analytics challenges"],
                        "personalization_tips": "Mention any specific Kaggle notebook or academic project you completed.",
                    },
                },
            },
            # Q14 - QA / SDET
            {
                "text": "How do you decide what test cases to automate versus what to test manually?",
                "slug": "test-cases-to-automate-versus-test-manually",
                "category": "technical-problem-solving",
                "role": "qa-sdet",
                "company": None,
                "is_star_method": False,
                "is_featured": False,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "I follow the standard test automation pyramid and ROI principle. I prioritize automation for repetitive, predictable test cases that run across every release—such as user login, core checkout flows, smoke tests, and regression suites. Automating these saves hours of manual work and prevents regression bugs. On the other hand, I keep exploratory testing, initial usability checks, and one-off edge cases manual, especially when a UI feature is in active flux. This balances fast test execution with sensible development effort.",
                        "key_points": ["Test automation pyramid and ROI", "Automating repetitive smoke and regression flows", "Keeping exploratory and fluctuating UI manual"],
                        "why_it_works": "Shows the candidate understands that 100% automation is a myth and focuses on practical engineering ROI.",
                        "common_mistakes": ["Claiming 'I automate 100% of everything'", "Not knowing the difference between smoke and regression testing"],
                        "personalization_tips": "Mention Selenium, Playwright, or Cypress as tools you have explored.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "My automation criteria are based on risk matrix, frequency of execution, and maintenance cost. High-risk business paths, core revenue funnels, and stable API endpoints are prime candidates for our automated CI/CD pipeline, catching defects within minutes of a pull request. Conversely, rapidly changing UX experiments, localization nuances, and accessibility workflows benefit from skilled manual exploratory testing. If the maintenance cost of an automated UI test exceeds the manual execution cost over three sprints, we evaluate whether an API-level integration test is more suitable.",
                        "key_points": ["Risk matrix and frequency metrics", "CI/CD integration for fast PR feedback", "Maintenance cost vs execution cost balance"],
                        "why_it_works": "Demonstrates test architecture maturity and concern for long-term test suite maintenance.",
                        "common_mistakes": ["Writing brittle UI tests when API tests would be faster and more stable"],
                        "personalization_tips": "Mention your experience with Playwright, Postman API testing, or GitHub Actions.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I structure our test strategy according to execution speed and flakiness cost. 70% of our automated coverage is concentrated at the unit and API integration levels using PyTest or JUnit, testing contracts, boundary conditions, and error status codes in milliseconds. End-to-end UI automation is reserved strictly for golden customer journeys using headless Playwright runners with smart retries and network mocking. Manual testing is dedicated to chaotic exploratory sessions, security penetration probes, and cross-browser visual validation.",
                        "key_points": ["Heavy concentration on API/integration tests to avoid flaky UI tests", "Headless browser execution in CI", "Exploratory and security manual testing"],
                        "why_it_works": "Directly tackles the industry-wide headache of flaky, slow automated test suites.",
                        "common_mistakes": ["Relying exclusively on slow end-to-end UI tests"],
                        "personalization_tips": "Mention test containerization with Docker or mock servers.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "I automate the tests that we have to run again and again, like login, signup, and payment checkout, because running them manually every day takes too much time. For new features where the design is still changing, or for checking how easy the website is to use, I do manual testing. This saves time and ensures good quality.",
                        "key_points": ["Automating repetitive daily tests", "Manual testing for new changing designs", "Focus on saving time and quality"],
                        "why_it_works": "Clear, logical, and easy for any interviewer to appreciate.",
                        "common_mistakes": ["Giving a confusing definition of automation"],
                        "personalization_tips": "Keep it straightforward and give practical examples.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "A balanced quality assurance strategy aligns testing investments with enterprise risk mitigation. We automate mission-critical business transactions and compliance checks to maintain continuous delivery readiness and auditability. Manual testing is strategically deployed for subjective user acceptance testing (UAT) and exploratory defect discovery. This maximizes test coverage while optimizing QA resource allocation.",
                        "key_points": ["Enterprise risk mitigation", "Auditability and continuous delivery readiness", "Strategic UAT resource allocation"],
                        "why_it_works": "Presents QA as a business enabler and risk shield.",
                        "common_mistakes": ["Viewing QA purely as a downstream checking department"],
                        "personalization_tips": "Mention compliance and user acceptance testing (UAT).",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "In my college project, I wrote manual test cases first in a spreadsheet to cover positive and negative scenarios. Once the main login flow was stable, I wrote a simple Python script with Selenium to automate opening the page and entering test credentials. I learned that having a clear manual test plan first makes writing automation much easier.",
                        "key_points": ["Writing manual test cases first", "Progressing to automation on stable flows", "Test plan discipline"],
                        "why_it_works": "Shows good sequential fundamentals without skipping essential steps.",
                        "common_mistakes": ["Jumping into automation code without understanding the test requirements"],
                        "personalization_tips": "Mention test scenario spreadsheets or Jira test tickets.",
                    },
                },
            },
            # Q15 - Cloud & DevOps
            {
                "text": "How do you ensure zero-downtime deployments and system reliability?",
                "slug": "zero-downtime-deployments-and-system-reliability",
                "category": "technical-problem-solving",
                "role": "cloud-devops",
                "company": None,
                "is_star_method": False,
                "is_featured": False,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "In our college cloud deployment workshop, we learned how Blue-Green and Rolling deployments prevent service downtime. Rather than stopping the running server to update code, a rolling deployment updates container pods incrementally behind a load balancer, verifying that each new instance passes health checks before routing user traffic to it. If any health check fails, the deployment automatically halts and rolls back to the previous stable version. I also believe in keeping database migrations backward-compatible so that old and new application versions can run simultaneously during the transition.",
                        "key_points": ["Rolling and Blue-Green deployment concepts", "Load balancer health checks", "Backward-compatible database migrations"],
                        "why_it_works": "Shows the candidate understands practical deployment architectures rather than just running manual git pulls on a live server.",
                        "common_mistakes": ["Thinking deployments require taking servers offline at midnight", "Ignoring database schema migration compatibility"],
                        "personalization_tips": "Mention Docker, Nginx, or GitHub Actions deployment steps.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Zero-downtime deployment is achieved through a combination of progressive delivery, decoupled database migrations, and comprehensive observability. We implement Canary releases via Kubernetes and service meshes, routing 5% of production traffic to the new revision while monitoring error budgets, p99 latency, and server logs in Datadog. For database changes, we strictly follow the expand-and-contract pattern: adding non-null columns as nullable first, deploying application code that reads both, and dropping legacy columns in a subsequent sprint. This guarantees zero impact on active user sessions.",
                        "key_points": ["Canary releases with traffic shifting", "Expand-and-contract database migration pattern", "Automated rollbacks based on error budget SLIs"],
                        "why_it_works": "Shows seasoned DevOps expertise and deep respect for database schema safety.",
                        "common_mistakes": ["Running disruptive ALTER TABLE operations during active peak traffic"],
                        "personalization_tips": "Mention your CI/CD tools (ArgoCD, GitLab CI, GitHub Actions) and observability stack.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Reliability is architected through immutability, graceful termination handling, and resilient load balancing. At the infrastructure level, our containers implement SIGTERM listeners to drain active HTTP connections within a 30-second window before shutting down. Readiness probes ensure pods do not receive traffic until caches and connection pools are warm. In tandem, we utilize Blue-Green DNS or ingress routing with automated circuit breakers that sever upstream traffic if 5xx thresholds exceed 0.1%, triggering an instantaneous zero-loss rollback.",
                        "key_points": ["Graceful SIGTERM connection draining", "Readiness vs liveness probes", "Circuit breakers and automated rollback triggers"],
                        "why_it_works": "Deeply technical, showing intimate knowledge of container lifecycles and network proxies.",
                        "common_mistakes": ["Ignoring connection draining and terminating user requests mid-flight"],
                        "personalization_tips": "Mention Kubernetes ingress, Envoy, or HAProxy.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "To update a website without any downtime, we do not shut down the server. Instead, we use two servers or containers behind a traffic router. We update the first server while the second one continues serving users. Once the update is verified and healthy, the router sends users to the new server and updates the other one. If something goes wrong, we instantly switch back to the working version so users never see an error.",
                        "key_points": ["Updating servers one at a time", "Traffic router switching", "Instant rollback if issues arise"],
                        "why_it_works": "Extremely clear, visually easy to picture, and accurate.",
                        "common_mistakes": ["Getting confused between backup and deployment"],
                        "personalization_tips": "Use simple words like 'router' and 'healthy'.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "System availability directly protects business revenue and brand trust. We establish rigorous Service Level Objectives (SLOs) and automated deployment gates that ensure every release satisfies security, performance, and compliance benchmarks prior to production rollout. By pairing infrastructure automation with clear disaster recovery protocols, we deliver continuous innovation while upholding high reliability commitments.",
                        "key_points": ["SLOs tied to business revenue", "Automated quality deployment gates", "Disaster recovery resilience"],
                        "why_it_works": "Positions DevOps as a fundamental revenue protection mechanism.",
                        "common_mistakes": ["Focusing only on tooling rather than business availability"],
                        "personalization_tips": "Mention 99.9% uptime SLA commitments.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "During my project, I set up a GitHub Actions workflow that automatically ran our unit tests on every pull request before merging into main. This prevented broken code from reaching our live site on Render. I learned that reliability starts with automated testing in the CI pipeline before code is ever deployed.",
                        "key_points": ["GitHub Actions CI test automation", "Preventing broken merges", "Building reliability habits early"],
                        "why_it_works": "Grounded in realistic student experience while demonstrating good engineering discipline.",
                        "common_mistakes": ["Pretending you managed a multi-region cloud cluster as a student"],
                        "personalization_tips": "Mention GitHub Actions or Docker hub workflows.",
                    },
                },
            },
            # Q16 - Business Analyst / APM
            {
                "text": "How do you prioritize competing feature requests from different business stakeholders?",
                "slug": "prioritizing-competing-feature-requests",
                "category": "technical-problem-solving",
                "role": "business-analyst-apm",
                "company": None,
                "is_star_method": False,
                "is_featured": False,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "I rely on objective prioritization frameworks like RICE (Reach, Impact, Confidence, and Effort) rather than subjective opinions. When organizing feature requests for our college tech fest app, both the sponsorship team and the cultural team wanted top billing on the homepage. I quantified each request: estimating how many students it would reach, the direct impact on attendance, our confidence in delivery, and the developer hours needed. Using this transparent scoring matrix helped both committees understand the final roadmap without interpersonal friction.",
                        "key_points": ["RICE scoring framework (Reach, Impact, Confidence, Effort)", "Quantifying subjective requests", "Transparent communication resolving friction"],
                        "why_it_works": "Demonstrates structured analytical thinking rather than arbitrary decision-making.",
                        "common_mistakes": ["Saying 'I do whatever the boss says first'", "Having no prioritization framework"],
                        "personalization_tips": "Explain the RICE formula concisely with numbers.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Stakeholder prioritization requires balancing strategic business OKRs, customer retention metrics, and engineering feasibility. I maintain a transparent product backlog scored via a combined RICE and Cost of Delay framework. When sales demands bespoke features for a single prospective client, I evaluate whether that capability aligns with our core product market vision or incurs unsustainable technical debt. I facilitate quarterly roadmap reviews where trade-offs are visualized clearly, ensuring executive alignment before development begins.",
                        "key_points": ["Strategic OKRs and Cost of Delay", "Evaluating bespoke sales requests vs product vision", "Transparent quarterly alignment reviews"],
                        "why_it_works": "Shows the candidate can stand firm on product strategy while remaining diplomatic with revenue teams.",
                        "common_mistakes": ["Saying yes to every stakeholder and burning out the engineering team"],
                        "personalization_tips": "Mention alignment with quarterly OKRs or Jira Product Discovery.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I prioritize features by analyzing their architectural dependencies, system complexity, and long-term maintainability alongside business ROI. Often, business stakeholders request high-visibility frontend features that require underlying data pipeline refactoring. I ensure that foundational technical enablers are scheduled in tandem with business features so we don't accumulate crippling technical debt while chasing short-term metrics.",
                        "key_points": ["Technical enablers alongside business features", "Architectural dependency mapping", "Preventing short-term debt accumulation"],
                        "why_it_works": "Ensures software can scale as new features are added.",
                        "common_mistakes": ["Ignoring technical architecture when estimating effort"],
                        "personalization_tips": "Mention user story mapping and technical spike tickets.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "When different people want different features, I look at two main things: how many users will benefit, and how much time it takes to build. I prioritize the features that help the most users with the least effort first. Then I sit with the team leaders and explain why we are doing task A before task B so everyone feels heard and respected.",
                        "key_points": ["Impact vs Effort balance", "Helping the most users first", "Clear respectful communication"],
                        "why_it_works": "Simple, practical, and common-sense oriented.",
                        "common_mistakes": ["Sounding biased toward one department"],
                        "personalization_tips": "Keep it calm and logical.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Feature prioritization is an exercise in resource optimization aligned with executive strategy. I utilize value-versus-effort matrices mapped against corporate financial targets and customer churn reduction. By establishing clear governance and objective criteria, I ensure technology investments generate maximum return while maintaining trust among departmental stakeholders.",
                        "key_points": ["Resource optimization against corporate targets", "Value vs Effort governance", "Maximizing technological ROI"],
                        "why_it_works": "Reflects corporate governance and strategic discipline.",
                        "common_mistakes": ["Appearing detached from engineering reality"],
                        "personalization_tips": "Mention corporate governance boards and steering committees.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "During my project, we had many ideas for extra features, but limited time before presentation day. Our team leader created a MoSCoW list (Must have, Should have, Could have, Won't have). We focused strictly on the 'Must-have' login and core booking flows first. I learned that finishing essential features thoroughly is much better than having five half-working features.",
                        "key_points": ["MoSCoW method (Must, Should, Could, Won't)", "Finishing core features before bells and whistles", "Discipline in execution"],
                        "why_it_works": "Practical, realistic, and displays high project discipline.",
                        "common_mistakes": ["Trying to build everything at once and finishing nothing"],
                        "personalization_tips": "Mention the MoSCoW categorization you used in college.",
                    },
                },
            },
            # Q17 - Salary Negotiation
            {
                "text": "What are your salary expectations for this role?",
                "slug": "salary-expectations-for-this-role",
                "category": "career-goals-fit",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": False,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "As a fresher entering the industry, my top priority is joining an organization with strong mentorship and opportunities to build production software. I am confident that [Company Name] follows competitive and fair market compensation standards for campus hires. I am comfortable with the standard compensation package offered by the company for this role.",
                        "key_points": ["Priority on learning and mentorship", "Confidence in company's standard campus bands", "Open and flexible attitude"],
                        "why_it_works": "Campus and fresher hiring uses fixed pay bands. Demanding non-standard numbers in campus HR rounds is a major red flag.",
                        "common_mistakes": ["Quoting an aggressive inflated figure from social media rumors", "Sounding dismissive of standard entry-level salaries"],
                        "personalization_tips": "Express gratitude for the opportunity and trust in their standard fresher band.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Based on my 3 years of hands-on experience in backend engineering and current market benchmarks for this role in India, I am targeting a compensation range between [X LPA] and [Y LPA] fixed, depending on the overall benefits structure and performance bonus. However, I am primarily interested in finding the right mutual fit and long-term growth opportunity, and I am open to discussing an offer that reflects the scope of responsibility.",
                        "key_points": ["Researched market range (X to Y LPA)", "Distinction between fixed and variable components", "Flexibility based on role scope"],
                        "why_it_works": "Professional, anchored in research, and leaves room for collaborative negotiation.",
                        "common_mistakes": ["Giving a single rigid number without a range", "Saying 'I will take anything you give'"],
                        "personalization_tips": "Research Glassdoor/AmbitionBox ranges for your exact years of experience before quoting.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "I am seeking a competitive package aligned with Senior Software Engineer compensation for distributed systems engineering, typically in the [X to Y LPA] range. Beyond the base salary, I place significant value on stock options or performance incentives that reward high engineering impact and system uptime.",
                        "key_points": ["Anchored to technical seniority and skill scarcity", "Appreciation for equity/performance upside", "Market-rate compensation"],
                        "why_it_works": "Shows the candidate understands total compensation including equity.",
                        "common_mistakes": ["Ignoring non-cash components like health insurance and RSUs"],
                        "personalization_tips": "Mention equity (ESOPs/RSUs) if interviewing with funded startups or MNCs.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "I know your company has a standard and fair salary structure for new graduates. I am happy to accept the company standard package for this role. My main goal right now is to join, learn well, and contribute to the team.",
                        "key_points": ["Trust in standard company pay", "Humility and eagerness to join", "Focus on contribution"],
                        "why_it_works": "Safe, polite, and avoids unnecessary friction.",
                        "common_mistakes": ["Arguing with the HR recruiter about salary on day one"],
                        "personalization_tips": "Say it with warmth and confidence.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "In considering compensation, I evaluate the total rewards package—including base salary, performance incentives, professional development allowances, and comprehensive healthcare benefits. Given the strategic responsibilities of this position, I anticipate an offer aligned with executive industry benchmarks for professionals with my track record. I am confident we can arrive at an equitable agreement.",
                        "key_points": ["Holistic evaluation of total rewards", "Executive industry benchmarking", "Confidence in reaching mutual agreement"],
                        "why_it_works": "Poised, experienced, and respectful of corporate compensation governance.",
                        "common_mistakes": ["Appearing purely transactional"],
                        "personalization_tips": "Frame compensation around the scope of responsibility.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "For this internship, my priority is learning the engineering standards of your team and proving myself as a capable developer. Whatever standard stipend the company provides for interns is completely acceptable to me.",
                        "key_points": ["Stipend is secondary to hands-on experience", "Acceptance of standard intern rate", "Focus on earning a full-time role"],
                        "why_it_works": "Interns who negotiate stipends aggressively often get passed over for equally skilled, humble peers.",
                        "common_mistakes": ["Demanding full-time employee salary as an intern"],
                        "personalization_tips": "Keep it short, humble, and polite.",
                    },
                },
            },
            # Q18 - Work Under Pressure
            {
                "text": "How do you manage stress and work effectively under tight deadlines?",
                "slug": "managing-stress-and-tight-deadlines",
                "category": "work-ethic-relocation",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": False,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "When faced with tight deadlines, I avoid panic by breaking the work into small, actionable checklists. During our final exam week, we had both semester exams and capstone project submissions scheduled in the same five days. I created a daily time-blocked schedule: dedicating morning hours to revision, afternoons to coding, and evenings to review. Taking short 10-minute walks and staying organized kept me calm. We submitted everything on schedule and cleared all exams with distinction. I learned that pressure is manageable when you plan methodically.",
                        "key_points": ["Checklists and time-blocking", "Balancing concurrent responsibilities (exams + capstone)", "Healthy stress management (short walks, clear plan)"],
                        "why_it_works": "Proves the student has experienced real academic crunch periods and responded with discipline rather than chaos.",
                        "common_mistakes": ["Saying 'I never feel stressed at all' (sounds untruthful)", "Saying 'I pull all-nighters every single day' (sounds unsustainable)"],
                        "personalization_tips": "Mention any heavy semester or hackathon experience.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "I manage pressure by distinguishing between urgent tasks and important tasks using Eisenhower prioritization. During critical client release windows, I establish clear boundaries, maintain proactive communication with leadership, and ensure the team avoids context switching. I also prioritize adequate rest and hydration, because tired engineers write buggy code that creates more pressure downstream. Calm, methodical execution always delivers better results than frantic overtime.",
                        "key_points": ["Eisenhower prioritization matrix", "Minimizing context switching", "Maintaining code quality under pressure"],
                        "why_it_works": "Demonstrates sustainable work practices that protect production software from sleep-deprived bugs.",
                        "common_mistakes": ["Glorifying burnout culture"],
                        "personalization_tips": "Mention how you manage production on-call stress.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Under tight production deadlines, I rely on automated test suites and continuous integration as my safety net. When pressure mounts to ship quickly, skipping tests is the most dangerous mistake an engineer can make. Automated unit and regression tests give me the confidence that rapid bug fixes have not broken existing functionality. Keeping observability dashboards open allows me to monitor system vital signs calmly during high-stress deployments.",
                        "key_points": ["Relying on CI/CD and tests as safety nets", "Refusing to skip testing during crises", "Observability metrics giving objective ground truth"],
                        "why_it_works": "Shows the candidate maintains high engineering standards even when pressured to cut corners.",
                        "common_mistakes": ["Admitting to pushing untested code to meet a deadline"],
                        "personalization_tips": "Mention automated smoke tests and canary rollouts.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "When I have a lot of work and little time, I write down all the tasks on paper. I do the most urgent task first without looking at the rest. After finishing each task, I tick it off. This helps me stay calm and focused. I also make sure to drink water and take small breaks so my mind stays fresh.",
                        "key_points": ["Writing tasks on paper", "One task at a time", "Staying calm and hydrated"],
                        "why_it_works": "Honest, simple, and effective.",
                        "common_mistakes": ["Showing signs of nervousness"],
                        "personalization_tips": "Speak calmly and steadily.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Executive pressure is an inherent aspect of delivering high-stakes commercial software. I manage it through disciplined risk mitigation, transparent stakeholder status updates, and emotional resilience. When unforeseen obstacles arise, I focus immediately on solutions and impact mitigation rather than assigning blame. This composure instills confidence across the delivery team.",
                        "key_points": ["Composure under commercial stakes", "Focusing on solutions over blame", "Inspiring team confidence"],
                        "why_it_works": "Demonstrates executive maturity and leadership presence.",
                        "common_mistakes": ["Complaining about demanding clients"],
                        "personalization_tips": "Highlight an escalation you navigated calmly.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "During my internship, when our team had a release deadline, I felt nervous at first. But my mentor advised me to focus on my assigned tickets one by one and ask for clarification early rather than staying stuck silently. Following their advice helped me complete my part on time with no stress.",
                        "key_points": ["Admitting initial nervousness honestly", "Following mentor's advice", "Early communication preventing bottlenecks"],
                        "why_it_works": "Shows coachability, honesty, and rapid adaptation.",
                        "common_mistakes": ["Hiding blockers from mentors due to fear"],
                        "personalization_tips": "Mention how standups helped you communicate progress.",
                    },
                },
            },
            # Q19 - Campus Placement General
            {
                "text": "Do you have any questions for us?",
                "slug": "do-you-have-any-questions-for-us",
                "category": "introductions",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "Yes, thank you for asking. I have two questions: First, for a fresher joining this team, what does a successful first 90 days look like, and what metrics or milestones define success? Second, what is the typical path of mentorship and training that entry-level engineers receive before being assigned to independent client modules?",
                        "key_points": ["First 90 days success criteria", "Mentorship and training structure", "Shows you are already visualizing doing great work in the role"],
                        "why_it_works": "Asking about the first 90 days shows you care about performing well immediately, not just passing the interview.",
                        "common_mistakes": ["Saying 'No, I don't have any questions' (signals disinterest)", "Asking 'When will you tell me if I am selected?'", "Asking about lunch hours or vacations"],
                        "personalization_tips": "Write these questions in your notebook and bring it to the interview.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "Yes, I would love to learn more about the team's immediate roadmap. What is the single biggest architectural or operational challenge your engineering group aims to solve over the next two quarters? Also, how does the team balance new product feature velocity against technical debt refactoring?",
                        "key_points": ["Architectural challenge inquiry", "Balance between feature velocity and technical debt", "Shows high-level engineering interest"],
                        "why_it_works": "Treats the interview as a two-way technical discussion between professional peers.",
                        "common_mistakes": ["Asking generic questions that could be answered by reading the homepage"],
                        "personalization_tips": "Tailor to the interviewer's background (Engineering Manager vs HR Director).",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Thank you. How does the engineering team handle on-call incident retrospectives and post-mortems? Do you follow blameless post-mortem practices, and how are the resulting action items tracked? Additionally, how do engineers participate in architectural RFC discussions across different teams?",
                        "key_points": ["Blameless post-mortem culture", "RFC architectural review process", "Engineering hygiene inquiry"],
                        "why_it_works": "Shows the candidate values a mature, healthy, and transparent engineering culture.",
                        "common_mistakes": ["Critiquing their technology without understanding their constraints"],
                        "personalization_tips": "Ask about their CI/CD deployment cadence.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "Yes, thank you. I wanted to ask: what is the most important skill or habit you recommend for a new joiner to succeed in your team? And what kind of projects do new freshers usually start working on?",
                        "key_points": ["Eagerness to succeed", "Interest in day-to-day fresher projects", "Respectful and thoughtful"],
                        "why_it_works": "Simple, respectful, and lets the interviewer share helpful advice.",
                        "common_mistakes": ["Saying 'No questions'"],
                        "personalization_tips": "Listen carefully to the interviewer's answer and thank them.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Yes, thank you. Given the company's recent strategic initiatives, how is this business unit positioned within the organization's overarching growth objectives over the next two to three years? Furthermore, what cultural attributes distinguish individuals who excel into long-term leadership here?",
                        "key_points": ["Strategic positioning within corporate growth", "Attributes of long-term leaders", "Executive-level perspective"],
                        "why_it_works": "Demonstrates ambition for meaningful, long-term organizational impact.",
                        "common_mistakes": ["Sounding rehearsed or pompous"],
                        "personalization_tips": "Reference a recent company press release or milestone.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "Thank you! What is the most common mistake you see interns make during their first month, and how can I avoid it to be as helpful to the team as possible?",
                        "key_points": ["Proactive desire to avoid mistakes", "Eagerness to be helpful to the team", "Humility and coachability"],
                        "why_it_works": "Interviewer will love this question because it shows self-awareness and an earnest desire to contribute.",
                        "common_mistakes": ["Asking about intern stipends or conversion guarantees"],
                        "personalization_tips": "Smile and take quick notes when the interviewer replies.",
                    },
                },
            },
            # Q20 - STAR Project Experience
            {
                "text": "Walk me through your most significant technical project: the problem, your role, and the outcome.",
                "slug": "walk-me-through-most-significant-project",
                "category": "technical-problem-solving",
                "role": "full-stack-engineer",
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "situation": "Our college medical clinic recorded student patient visits, prescriptions, and inventory using physical paper registers, causing medicine stockouts and long queues.",
                        "task": "As the full-stack developer in a 3-person team, I designed and deployed an automated web-based clinic management system.",
                        "action": "I designed the PostgreSQL relational schema, built REST APIs with Django, and created a responsive React frontend. I implemented role-based access control for doctors and pharmacists, and set up automated low-stock email alerts using Celery background workers.",
                        "result": "The clinic adopted our system live on campus, reducing patient wait times by 40% and eliminating stock discrepancies for over 1,500 monthly student visits.",
                        "sample_response": "My most significant project was an automated campus health center management portal. Previously, our college clinic tracked over 1,500 monthly student visits on paper registers, leading to medicine stockouts and long queues. As the full-stack developer in our three-person team, I designed the PostgreSQL relational database schema, developed secure Django REST APIs, and built a clean React dashboard for the medical staff. I introduced automated low-inventory alerts using background workers so pharmacists received notifications before essential medicines ran out. The college health center deployed our platform live, which reduced student check-in wait times by 40% and eliminated pharmacy stock discrepancies entirely.",
                        "key_points": ["Real problem with measurable campus impact", "Full-stack ownership (PostgreSQL, Django, React, Celery)", "Live deployment and quantifiable results (40% wait time reduction)"],
                        "why_it_works": "Proves the student builds software that solves real human problems rather than generic tutorial clones.",
                        "common_mistakes": ["Talking about a project you only copied from YouTube", "Claiming you did everything without acknowledging teammates", "No measurable outcome"],
                        "personalization_tips": "Replace with your actual capstone or major project and its specific tech stack and numbers.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "situation": "Our legacy e-commerce platform suffered from cart abandonments due to a slow, synchronous 4-step checkout sequence that took 3.8 seconds to complete.",
                        "task": "Lead the backend re-architecture into a single-click asynchronous checkout pipeline achieving sub-500ms response times.",
                        "action": "I decoupled payment verification from order generation using an event-driven architecture with Kafka. I introduced distributed Redis locks to prevent double-charging and wrote automated load test simulations using k6 to validate performance under 10,000 virtual users.",
                        "result": "Checkout latency dropped from 3.8s to 320ms, increasing mobile checkout conversion by 14% and generating an estimated 2.2 crore INR in additional annual GMV.",
                        "sample_response": "At [Company], our e-commerce checkout flow was losing customers due to an unoptimized 3.8-second synchronous sequence across inventory, payment, and notification services. I led the backend re-architecture. I transitioned the sequence to an event-driven pipeline powered by Kafka and Redis caching, ensuring inventory reservations used atomic locks to prevent race conditions. After validating concurrency resilience under 10,000 simulated users with k6, we rolled out the service via canary deployments. Checkout response time plummeted to 320ms, driving a 14% uplift in conversion and contributing significantly to top-line revenue.",
                        "key_points": ["Quantifiable business and latency metrics (3.8s to 320ms, 14% conversion lift)", "Event-driven architecture with Kafka and Redis", "Concurrency testing under load"],
                        "why_it_works": "Connects architectural engineering directly to corporate revenue growth.",
                        "common_mistakes": ["Describing code syntax instead of system architecture and business results"],
                        "personalization_tips": "Adapt metrics (conversion, latency, user count) to your actual project achievements.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "situation": "Our multi-tenant analytics engine was experiencing severe CPU throttling during large aggregations over historical timeseries tables.",
                        "task": "Optimize relational query performance and storage without migrating to expensive specialized timeseries infrastructure.",
                        "action": "I implemented PostgreSQL table partitioning by month, restructured composite indexes to match query predicates, and introduced materialized views with incremental hourly refreshes. I tuned PostgreSQL shared_buffers and work_mem parameters in production.",
                        "result": "Query execution time dropped by 88% (from 12s to 1.4s), reducing database server CPU utilization from 90% peak to under 35%.",
                        "sample_response": "In our analytics service, multi-tenant aggregations over historical timeseries data were causing CPU saturation and query timeouts exceeding 12 seconds. I led the performance re-engineering. I analyzed query plans using EXPLAIN ANALYZE, partitioned tables by date ranges, and eliminated sequential table scans with tailored B-tree and BRIN indexes. I also introduced materialized views with incremental hourly refreshes. These optimizations slashed average query execution by 88% down to 1.4s, while cutting our cloud database instance size in half.",
                        "key_points": ["Deep database diagnostic skills (EXPLAIN ANALYZE, BRIN indexes)", "Table partitioning and materialized views", "88% latency drop and 50% infrastructure cost savings"],
                        "why_it_works": "Displays masterful database tuning and practical cost frugality.",
                        "common_mistakes": ["Throwing more hardware at a problem instead of optimizing queries"],
                        "personalization_tips": "Mention indexing strategies (B-Tree, GIN, BRIN) and profiling tools.",
                    },
                    AnswerProfile.SIMPLE: {
                        "situation": "In our college, students had trouble finding lost items like ID cards, calculators, and books on campus.",
                        "task": "My team decided to create an easy website where students could post lost and found items.",
                        "action": "I built the database and the search feature using Python and SQL. Users could upload a photo and search by category or location.",
                        "result": "Over 200 lost items were successfully returned to students in the first semester, and our college praised our work.",
                        "sample_response": "For our college project, my team built a 'Lost and Found' web application for our campus. Before this, students posted lost notices on noticeboards where nobody saw them. I was responsible for designing the database and the search filters. I wrote Python code so students could easily upload a photo, describe where they lost the item, and search by keywords. During the first semester, more than 200 items, including student ID cards and calculators, were returned to their owners. It felt wonderful to build something that directly helped our friends.",
                        "key_points": ["Helpful campus problem", "Clear personal responsibility (database + search)", "Real human impact (200+ returned items)"],
                        "why_it_works": "Relatable, heartwarming, and clearly explains what the candidate built.",
                        "common_mistakes": ["Making the project sound like Google search when it was a campus app"],
                        "personalization_tips": "Highlight the positive feedback from real users.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "situation": "An enterprise client required a centralized portal for vendor compliance auditing across five regional manufacturing facilities.",
                        "task": "Deliver an audit-compliant, secure web platform within a strict four-month contractual milestone.",
                        "action": "I established agile sprint governance, conducted weekly alignment reviews with plant managers, and oversaw the implementation of role-based security and encrypted data exports.",
                        "result": "The project was delivered on budget and on schedule, successfully passing third-party ISO compliance audits with zero non-conformity findings.",
                        "sample_response": "I managed the delivery of a centralized vendor compliance audit portal for an industrial client across five manufacturing facilities. The deliverable faced stringent ISO regulatory standards and a fixed four-month timeline. I established structured sprint governance, aligned disparate plant managers through weekly demos, and ensured the engineering team prioritized end-to-end audit logging and data encryption. The platform launched on time and achieved 100% compliance during external audits.",
                        "key_points": ["Strict contractual milestone delivery", "Cross-facility stakeholder alignment", "100% regulatory audit compliance"],
                        "why_it_works": "Demonstrates dependable project leadership and enterprise delivery rigor.",
                        "common_mistakes": ["Focusing on interpersonal complaints instead of governance"],
                        "personalization_tips": "Mention ISO, SOC2, or specific industry compliance standards.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "situation": "During my summer internship, the engineering team had an internal dashboard where developers manually checked database migration statuses across staging environments.",
                        "task": "Automate this manual verification to save senior engineers' time every morning.",
                        "action": "I wrote a lightweight Python CLI tool that queried each environment's health endpoint, checked git commit hashes, and displayed a color-coded status summary in the terminal or on Slack.",
                        "result": "The tool saved our 12-person team approximately 20 minutes every morning and was officially adopted into the team's onboarding guide.",
                        "sample_response": "During my summer internship, our developers spent 15 to 20 minutes every morning manually checking staging environments to see which migrations had run. I asked my team lead if I could build a script to automate this. I wrote a Python CLI tool that queried our staging health endpoints, compared the deployed commit hashes against the main branch, and posted a green/red status summary to our team Slack channel. The senior engineers loved it, and my lead added the tool to the official developer onboarding documentation.",
                        "key_points": ["Identifying real developer pain points", "Building internal automation that saves time", "Inclusion in company onboarding documentation"],
                        "why_it_works": "Proves the intern added tangible value to the everyday lives of their colleagues.",
                        "common_mistakes": ["Calling a small script an 'AI enterprise platform'"],
                        "personalization_tips": "Mention Python libraries like requests, click, or rich.",
                    },
                },
            },
        ]

        question_count = 0
        version_count = 0

        for q_def in questions_definitions:
            cat_obj = categories[q_def["category"]]
            role_obj = roles.get(q_def["role"]) if q_def["role"] else None
            comp_obj = companies.get(q_def["company"]) if q_def["company"] else None

            question, _ = Question.objects.update_or_create(
                slug=q_def["slug"],
                defaults={
                    "text": q_def["text"],
                    "category": cat_obj,
                    "role": role_obj,
                    "company": comp_obj,
                    "is_star_method": q_def["is_star_method"],
                    "is_featured": q_def["is_featured"],
                    "status": ContentStatus.PUBLISHED,
                },
            )
            question_count += 1

            for profile, ans_data in q_def["answers"].items():
                AnswerVersion.objects.update_or_create(
                    question=question,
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
                version_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded {question_count} questions and {version_count} complete answer versions!"
            )
        )
