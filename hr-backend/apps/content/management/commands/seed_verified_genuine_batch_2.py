"""
Management command to seed Batch 2 of verified, genuine HR questions, puzzles, and critical engineering questions.
Written in natural, simple, human-like spoken English with all 6 realistic answer profiles.

Questions included:
1. Service bond / employment agreement (2-year commitment) [Work Ethic]
2. Teammate taking credit for your code/project [Situational STAR]
3. Disagreeing with manager's technical decision [Conflict & Failure STAR]
4. Puzzle: 8 identical balls with 1 heavier ball in 2 weighings [Puzzles]
5. Puzzle: 4 people crossing narrow bridge with 1 torch in 17 minutes [Puzzles]
6. Unit tests vs feature delivery speed philosophy [Critical Engineering]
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
    help = "Seed Batch 2 of verified genuine HR questions, puzzles, and engineering fundamentals."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Starting verified genuine batch 2 seed..."))

        cats = {c.slug: c for c in Category.objects.all()}
        roles = {r.slug: r for r in Role.objects.all()}
        comps = {c.slug: c for c in Company.objects.all()}

        questions_data = [
            # =========================================================================
            # Q37: THE 2-YEAR SERVICE BOND / EMPLOYMENT AGREEMENT
            # =========================================================================
            {
                "text": "Our company requires a 2-year service agreement (bond). Are you comfortable signing it?",
                "slug": "service-bond-and-employment-agreement",
                "category": "work-ethic-relocation",
                "role": None,
                "company": comps.get("tcs"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "Yes, I am completely comfortable signing the 2-year service agreement. As a fresher stepping out of college, I know that the company invests significant time, senior mentorship, and training resources to transition us into productive software engineers during the first few months. In return, staying for at least two years gives me the runway to not just learn the tools, but actually take ownership of modules and deliver meaningful value back to the team. Two years is a very healthy, natural duration to build solid engineering fundamentals, so the bond is not an obstacle for me.",
                        "key_points": [
                            "Comfortable with the commitment without hesitation or defensiveness",
                            "Recognizes the company's upfront training investment in freshers",
                            "Views 2 years as the ideal duration to build deep engineering mastery",
                        ],
                        "why_it_works": "Indian IT firms (TCS, Wipro, Infosys, Cognizant) ask this to weed out candidates planning to leave after initial training for higher studies or off-campus hunting. An unhesitating, practical answer removes recruiter anxiety.",
                        "common_mistakes": [
                            "Hesitating, negotiating, or asking 'Is the bond strictly enforced?'",
                            "Sounding like a captive or complaining about legal bonds",
                            "Making false promises while secretly applying elsewhere",
                        ],
                        "personalization_tips": "Mention that your focus is on stability and learning enterprise workflows.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "While lateral engineering roles typically operate on notice periods rather than bonds, I evaluate opportunities through the lens of long-term tenure. In enterprise software, it takes six to nine months just to understand the domain nuances, legacy architectures, and organizational workflows. Moving around in less than two years prevents an engineer from seeing the long-term impact of their architectural choices or seeing a system through multiple release cycles. My career strategy is built on staying long enough to make measurable business impact, so committing to a multi-year tenure is completely aligned with my goals.",
                        "key_points": [
                            "Focuses on long-term ownership over job hopping",
                            "Understands that real architectural impact takes 18-24 months to materialize",
                        ],
                        "why_it_works": "Shows senior-level maturity. Employers value experienced developers who want to stay and own systems rather than jump for 15% salary increments every year.",
                        "common_mistakes": ["Acting offended that a bond or tenure question was asked"],
                        "personalization_tips": "Highlight past tenures where you saw a product from design to steady state.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "From an engineering perspective, jumping between codebases every six months only gives you superficial tutorial knowledge. To truly understand distributed caching, database indexing under high concurrency, and production reliability, you have to live with the code you write across multiple sprint cycles and bug triages. A two-year commitment provides the exact depth needed to evolve from writing isolated functions to architecting robust systems. That is the depth I am looking to achieve here.",
                        "key_points": [
                            "Differentiates superficial tutorial knowledge from deep systems mastery",
                            "Living with the code you write across production cycles",
                        ],
                        "why_it_works": "Connects company loyalty to technical craftsmanship.",
                        "common_mistakes": ["Focusing only on legal paperwork instead of learning depth"],
                        "personalization_tips": "Mention specific backend challenges (e.g., database refactoring) that take time to learn.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "Yes, I have no problem signing the agreement. When I join as a fresher, the company will spend time and effort teaching me technologies that I never worked on in college. It is only fair that I stay and work hard for the company after getting that training. Two years is a good amount of time for me to learn well, do good work, and become an experienced developer.",
                        "key_points": [
                            "Simple, grateful, and honest mindset",
                            "Recognizes mutual fairness",
                            "Natural conversational English",
                        ],
                        "why_it_works": "Clean, humble, and directly reassuring.",
                        "common_mistakes": ["Over-explaining or sounding suspicious"],
                        "personalization_tips": "Keep your tone friendly and straightforward.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "I view a service agreement as a structured mutual commitment. An organization provides formal training, infrastructure, and client exposure, and in exchange, expects operational continuity and a reliable return on human capital investment. I understand the business rationale behind retention agreements and am fully prepared to fulfill the contractual tenure as part of my career progression with the firm.",
                        "key_points": [
                            "Structured mutual commitment and return on capital",
                            "Professional respect for organizational retention policies",
                        ],
                        "why_it_works": "Demonstrates corporate literacy and executive understanding.",
                        "common_mistakes": ["Using hostile legal language"],
                        "personalization_tips": "Maintain a calm, professional tone.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "As an intern aiming for a full-time role, a two-year commitment is something I would welcome with open arms. My priority right now is to find a team with strong senior mentors where I can anchor myself, learn best practices, and contribute consistently. Knowing that I have a clear two-year roadmap to grow from an intern into a dependable engineer gives me stability and focus.",
                        "key_points": [
                            "Welcomes the opportunity for long-term growth",
                            "Desire for stable mentorship over instability",
                        ],
                        "why_it_works": "Shows enthusiasm and genuine appreciation for the job opportunity.",
                        "common_mistakes": ["Treating the internship as just a certificate hunt"],
                        "personalization_tips": "Share your appreciation for the team's engineering culture.",
                    },
                },
            },

            # =========================================================================
            # Q38: TEAMMATE TAKING SOLE CREDIT FOR YOUR WORK
            # =========================================================================
            {
                "text": "What would you do if you discovered that a teammate took sole credit for a project or feature that you built?",
                "slug": "teammate-taking-credit-for-your-work",
                "category": "situational-judgment",
                "role": None,
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "If I found out a teammate presented our project work without acknowledging my contribution, my first rule is to stay calm and never start an argument in public or on a group chat. In many cases, it is an honest oversight rather than bad intentions. I would speak to the teammate privately and say: 'Hey, I noticed during the demo that the authentication and database modules were presented without mentioning who built them. When we send out the project summary email, could you make sure both our names are listed for those sections?' If they agree, the issue is settled gracefully. To prevent this in the future, I make sure my contributions are visible naturally—committing code under my own GitHub username, sharing regular progress notes on Slack, and presenting my own modules during group demos.",
                        "situation": "A teammate presented a shared project demo without giving credit for my modules.",
                        "task": "Restore fair credit attribution without creating toxic team drama.",
                        "action": "Had a calm 1-on-1 private conversation, then adopted visible collaboration habits (Git commits, demo ownership).",
                        "result": "Resolved the misunderstanding peacefully and established transparent contribution records.",
                        "key_points": [
                            "First instinct: Calmness, assuming goodwill, and private 1-on-1 conversation",
                            "Polite, direct request to include both names in follow-up documentation",
                            "Systemic preventive habits: Git commit logs and demoing your own work",
                        ],
                        "why_it_works": "Shows emotional maturity. Interviewers hate drama and office politics; candidates who handle friction through private dialogue and documentation are invaluable.",
                        "common_mistakes": [
                            "Saying 'I will complain to the manager immediately' (shows inability to resolve peer friction)",
                            "Starting a toxic argument on a public Slack channel",
                            "Passive-aggressively refusing to help the teammate in the future",
                        ],
                        "personalization_tips": "Share a college lab or hackathon experience where team credit had to be clarified.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "In production environments, credit misattribution usually happens because people rush through slides, not because they are evil. A while back, a peer presented our quarterly infrastructure cost savings to senior leadership without acknowledging the automated cleanup scripts I wrote that drove 60% of those savings. Instead of escalating or complaining to my manager, I scheduled a 10-minute coffee sync with the peer. I said: 'Great presentation to the VP today! I noticed the EC2 termination numbers were highlighted; on the upcoming architecture newsletter, I'd appreciate being co-authored since I built the automation engine.' He apologized immediately and looped me into the executive thread. More importantly, I learned to practice 'engineered visibility'—publishing technical RFCs under my name, demoing my own PRs in sprint showcases, and sending weekly sprint highlights. When your work is documented transparently in Jira and Git, credit takes care of itself.",
                        "situation": "Peer presented quarterly cost savings without attributing my automation scripts.",
                        "task": "Correct the attribution with leadership while strengthening peer trust.",
                        "action": "Conducted a friendly private sync, requested co-authorship on the follow-up newsletter, and systematized personal visibility.",
                        "result": "Co-authored the executive report, preserved a positive peer relationship, and instituted sprint demo ownership.",
                        "key_points": [
                            "Private 1-on-1 coffee chat assuming no malice",
                            "Engineered visibility: RFCs, sprint showcases, and Jira/Git transparency",
                            "Preserved high-trust peer collaboration",
                        ],
                        "why_it_works": "Demonstrates executive maturity. Resolving credit gracefully while setting up transparent workflows is a masterclass in corporate navigation.",
                        "common_mistakes": ["Escalating to HR or management before having a basic private conversation"],
                        "personalization_tips": "Mention your practice of writing sprint demo recaps.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "In modern software engineering, you never need to rely on word-of-mouth credit because source control provides an immutable audit trail. Every line of code has git blame, every feature has pull request reviews, and every ticket has linked merge commits. If a colleague misrepresents ownership, I never engage in subjective arguments. In sprint reviews and standups, I let telemetry and artifacts do the talking: 'As seen in PR #142 and the benchmark dashboard, the memory reduction was achieved by the indexing migration I deployed last Tuesday.' Facts, commit hashes, and telemetry data establish absolute truth without any emotional friction.",
                        "key_points": [
                            "Immutable audit trails: Git blame, PR history, and ticket links",
                            "Letting telemetry, dashboards, and commit hashes speak for themselves",
                            "Fact-based communication eliminates emotional conflict",
                        ],
                        "why_it_works": "Shows high technical pragmatism—source control is the single source of truth.",
                        "common_mistakes": ["Failing to mention personal communication alongside Git logs"],
                        "personalization_tips": "Reference your habit of writing thorough PR descriptions with before/after benchmarks.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "I would not get angry or start an argument in front of the whole team. First, I would talk to the teammate privately and politely. I would say: 'I noticed you showed the project today, but you forgot to mention that I also worked hard on the backend part. Can you please mention my name in the project notes?' Most of the time, people say sorry and fix it. To avoid this happening again, I always make sure my code is saved with my name on GitHub and I speak up in team meetings about what I am building.",
                        "key_points": [
                            "Simple, polite, and private communication",
                            "Direct and kind request to fix the notes",
                            "Pushing code with own GitHub username as a habit",
                        ],
                        "why_it_works": "Grounded, sincere, and free of unnecessary corporate jargon.",
                        "common_mistakes": ["Crying, gossiping, or complaining to others behind their back"],
                        "personalization_tips": "Explain how you handle group study or college team assignments.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Maintaining professional dignity and operational cohesion is paramount. I address attribution oversights through direct, diplomatic bilateral dialogue, focusing on the documentation of deliverables. I request that project artifacts—such as meeting minutes, sprint release notes, and stakeholder summaries—accurately reflect cross-functional contributions. Furthermore, I ensure governance tools such as RACI matrices and Jira boards are kept updated so that project ownership is transparent across all management tiers.",
                        "key_points": [
                            "Bilateral diplomatic dialogue",
                            "Formal documentation: meeting minutes, sprint release notes",
                            "Governance via RACI matrices and project tracking tools",
                        ],
                        "why_it_works": "Exemplifies corporate governance and executive decorum.",
                        "common_mistakes": ["Sounding pedantic without showing genuine empathy"],
                        "personalization_tips": "Mention your familiarity with sprint tracking tools like Jira.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "During my college project, a team member presented our mobile app UI to our professor and forgot to mention that I built the backend database and API. Instead of getting upset in class, I waited until after the lecture and spoke to him gently: 'Hey, I put in a lot of late nights on the backend; could we send a quick email to the professor together explaining the work split?' He felt terrible, apologized immediately, and sent the email. That taught me to always share regular progress updates on our shared document or GitHub repo so everyone knows who did what right from day one.",
                        "key_points": [
                            "Real relatable college story",
                            "Waited until after class to speak gently",
                            "Established proactive documentation habits",
                        ],
                        "why_it_works": "Honest, human, and shows practical maturity at the student/intern level.",
                        "common_mistakes": ["Blaming the teammate for being selfish"],
                        "personalization_tips": "Share a real story from a college presentation or lab.",
                    },
                },
            },

            # =========================================================================
            # Q39: DISAGREEING WITH MANAGER'S TECHNICAL DECISION
            # =========================================================================
            {
                "text": "Tell me about a time you strongly disagreed with your team lead or manager's technical direction. How did you handle it?",
                "slug": "disagreeing-with-managers-technical-decision",
                "category": "conflict-failure",
                "role": roles.get("sde-backend"),
                "company": None,
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "During our final-year college project, our team lead wanted to store all user passwords in plain text in our database to save time before our mid-term evaluation. I strongly disagreed because storing unhashed passwords is a serious security vulnerability and bad engineering practice. Instead of just arguing or telling him his idea was terrible, I spent 45 minutes writing a small proof of concept in Node.js using bcrypt. I timed the hashing and showed the team that adding secure password hashing added less than 5 milliseconds to the request and required just 10 lines of code. When the lead saw how simple and fast it was, he immediately agreed to adopt it. That experience taught me: the best way to disagree with a technical decision is not by arguing, but by building a quick proof of concept that proves a better way with data.",
                        "situation": "Team lead proposed storing plain-text passwords to save time before an evaluation.",
                        "task": "Persuade the team to adopt proper security without delaying the project deadline.",
                        "action": "Built a 10-line working proof of concept with bcrypt showing negligible latency.",
                        "result": "Lead adopted password hashing immediately; project passed review with security praised by the panel.",
                        "key_points": [
                            "Constructive dissent through a working proof of concept (PoC)",
                            "Showed that security took only 10 lines of code and 5ms latency",
                            "Never attacked the person; let the code and numbers persuade",
                        ],
                        "why_it_works": "Demonstrates constructive initiative. Freshers who build quick prototypes rather than arguing make exceptional engineers.",
                        "common_mistakes": [
                            "Saying 'I never disagree with my lead, I just follow orders'",
                            "Saying 'I fought with my lead and refused to work until they listened'",
                            "Complaining behind the lead's back to other students",
                        ],
                        "personalization_tips": "Choose an instance where you demonstrated a better library, algorithm, or database schema through a mini demo.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "I practice the engineering principle of 'Disagree and Commit'. In my previous company, my manager proposed building a custom in-memory caching layer instead of spinning up an Amazon ElastiCache Redis cluster to save budget. I was concerned that managing distributed cache invalidation, thread safety, and memory leaks on EC2 instances would create severe operational overhead. I scheduled a 30-minute technical review and presented a one-page RFC with latency benchmarks and a total-cost-of-ownership comparison. The data demonstrated that maintaining custom caching code would consume 15 developer hours a month, exceeding the $50 Redis monthly bill. My manager reviewed the numbers and agreed to adopt Redis. More importantly, had my manager still insisted on custom caching, I would have committed 100% to building it cleanly. Once a final decision is made, you support the team completely.",
                        "situation": "Manager proposed custom in-memory caching to save cloud budget.",
                        "task": "Demonstrate the operational risks and total cost of ownership of custom cache maintenance.",
                        "action": "Authored a 1-page RFC comparing developer maintenance hours against managed Redis cloud costs.",
                        "result": "Manager approved Redis cluster; zero cache invalidation bugs and 99.99% uptime achieved.",
                        "key_points": [
                            "Total Cost of Ownership (TCO) analysis: Developer hours vs Cloud bill",
                            "One-page RFC with objective trade-offs",
                            "'Disagree and Commit' philosophy",
                        ],
                        "why_it_works": "Shows mature engineering leadership. Tech leads love developers who bring data and TCO comparisons, but unite behind final decisions.",
                        "common_mistakes": ["Passive-aggressively dragging your feet after a manager decides"],
                        "personalization_tips": "Mention an architectural choice where you compared AWS costs or maintenance debt.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "Technical disagreements should be settled by telemetry, flame graphs, and failure-mode analysis rather than seniority. When my lead wanted to use synchronous REST calls between our ordering and payment services, I mapped the failure cascade: any latency spike in the third-party payment gateway would block incoming order threads and crash our API gateway. I created a Locust load test simulating a 2-second gateway delay at 500 requests per second. The dashboard clearly showed thread pool exhaustion within 45 seconds. Seeing the thread starvation graph convinced the lead to pivot to an asynchronous event-driven architecture using Kafka/RabbitMQ. When you present concrete failure simulations, technical alignment becomes effortless.",
                        "situation": "Lead wanted synchronous REST calls across critical service boundaries.",
                        "task": "Prove that cascading failure would bring down the entire system under load.",
                        "action": "Constructed a Locust load test simulating upstream delay; demonstrated thread pool starvation graphs.",
                        "result": "Migrated to asynchronous event-driven queues with zero thread pool drops under load.",
                        "key_points": [
                            "Failure cascade analysis and thread starvation simulation",
                            "Used Locust load testing to generate empirical graphs",
                            "Pivoted to asynchronous event-driven messaging",
                        ],
                        "why_it_works": "Hardcore engineering depth. Letting load tests and thread dumps settle architectural disputes is the gold standard.",
                        "common_mistakes": ["Trading personal opinions on architectural patterns"],
                        "personalization_tips": "Mention load testing tools like Locust, k6, or JMeter.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "If I disagree with my lead, I never shout or say 'your idea is bad'. I listen carefully first to understand why they prefer their way. Then, I politely explain my point with a simple working example. For example, in a college project, my teammate wanted to store all user data inside text files instead of a database. Instead of arguing, I showed him how searching through a text file becomes very slow after 100 rows, while SQLite was fast and took only two lines of setup. He saw the difference with his own eyes and agreed. But if my manager listens to me and still decides to go with their choice, I respect their experience and do my best to make it succeed.",
                        "key_points": [
                            "Listens carefully first without interrupting",
                            "Shows a working comparison rather than arguing",
                            "Respects final decision and works hard regardless",
                        ],
                        "why_it_works": "Humility, common sense, and high emotional intelligence.",
                        "common_mistakes": ["Being stubborn or sulking when your idea is not picked"],
                        "personalization_tips": "Share a simple tool comparison like SQLite vs text files.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Constructive dissent is essential for organizational risk mitigation. When I hold a divergent technical perspective from leadership, I prepare a structured trade-off evaluation comparing performance, maintainability, and delivery risk. I present this analysis during architectural reviews with calm professional detachment. If leadership determines that business constraints necessitate the alternative path, I transition immediately from advocacy to flawless execution. Professionalism means voicing risks with evidence, but aligning fully with organizational leadership once a decision is finalized.",
                        "key_points": [
                            "Structured trade-off evaluation",
                            "Transition from advocacy to flawless execution",
                            "Professional detachment and corporate alignment",
                        ],
                        "why_it_works": "Shows executive presence and institutional maturity.",
                        "common_mistakes": ["Sounding overly rigid or combative"],
                        "personalization_tips": "Deliver with measured, calm voice pacing.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "As an intern, when I noticed that an API query was doing a full table scan without an index, I felt nervous about questioning the senior developer's code. Instead of saying 'this query is slow', I approached him during office hours with curiosity: 'I was looking at this query plan and noticed it scans the whole table; could adding an index on user_id speed this up, or is there an architectural reason we avoided it?' The senior engineer smiled, looked at the query, and said: 'Great catch! That was missed in our initial sprint.' He let me write the migration script. That taught me that asking humble questions with curiosity is the best way to voice a different technical view.",
                        "key_points": [
                            "Humble approach framed as curiosity rather than criticism",
                            "Valid technical catch: full table scan missing an index",
                            "Earned senior respect and wrote the migration script",
                        ],
                        "why_it_works": "Perfect intern answer: respectful, technically sharp, and shows great collaboration.",
                        "common_mistakes": ["Acting like an arrogant know-it-all as an intern"],
                        "personalization_tips": "Share an experience where you spotted an unindexed column or missing error check.",
                    },
                },
            },

            # =========================================================================
            # PUZZLE 3: 8 IDENTICAL BALLS & 1 BALANCE SCALE (2 WEIGHINGS)
            # =========================================================================
            {
                "text": "Puzzle: You have 8 identical-looking billiard balls. 7 weigh the exact same, but 1 is slightly heavier. What is the minimum number of weighings on a two-pan balance scale needed to guarantee finding the heavy ball?",
                "slug": "puzzle-8-balls-balance-scale-minimum-weighings",
                "category": "puzzles-analytical-riddles",
                "role": None,
                "company": comps.get("infosys"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "The minimum number of weighings needed is exactly 2 weighings. Here is the step-by-step logic:\n\nStep 1: Divide the 8 balls into three groups: Group A (3 balls), Group B (3 balls), and Group C (2 balls).\n\nStep 2 (Weighing 1): Place Group A on the left pan and Group B on the right pan (leave Group C on the table).\nThere are two possible outcomes:\n- Outcome 1 (They balance): If both sides are equal, the heavy ball is NOT in Group A or B. It must be in Group C (the 2 balls on the table). For Weighing 2, put one ball from Group C on the left and the other on the right. Whichever side drops down is the heavy ball! Found in 2 weighings.\n- Outcome 2 (One side is heavier): Say Group A drops down. The heavy ball is definitely one of those 3 balls. For Weighing 2, take any 2 balls from Group A and put one on the left pan and one on the right pan (leave the 3rd ball on the table). If one pan drops, that is the heavy ball. If they balance equally, the 3rd ball left on the table is the heavy ball!\n\nIn all possible scenarios, exactly 2 weighings are guaranteed to find the heavy ball.",
                        "key_points": [
                            "Correct answer: Exactly 2 weighings",
                            "Partitioning strategy: 3 + 3 + 2 divide and conquer",
                            "Weighing 1: 3 vs 3 isolates the heavy ball to a group of 2 or 3",
                            "Weighing 2: 1 vs 1 pinpointing the exact ball",
                        ],
                        "why_it_works": "Classic campus placement puzzle (Infosys, TCS Ninja, Zoho). Explaining the 3+3+2 partition proves you understand ternary search rather than dividing blindly into 4 and 4.",
                        "common_mistakes": [
                            "Dividing into 4 vs 4 (which takes 3 weighings: 4v4 -> 2v2 -> 1v1)",
                            "Forgetting that a balance scale has 3 states: Left heavy, Right heavy, or Equal",
                            "Guessing 1 weighing or getting confused between outcomes",
                        ],
                        "personalization_tips": "Explain the three states of a balance scale to show your intuition.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "The answer is 2 weighings. This is an information theory problem. A balance scale is a ternary comparator with three distinct outcomes: Left > Right, Left < Right, or Left == Right. Therefore, $k$ weighings can distinguish at most $3^k$ states. For $k=1$, $3^1 = 3 < 8$, so 1 weighing is impossible. For $k=2$, $3^2 = 9 \\ge 8$, which proves a 2-weighing algorithm is theoretically possible. To achieve this theoretical bound, we partition the 8 items into three balanced sets corresponding to the three comparator states: Group 1 (3 items), Group 2 (3 items), and Group 3 (2 items). Weighing Group 1 against Group 2 yields the containing subset in 1 step (reducing candidates to $\\le 3$). A second ternary comparison between 2 candidates from that subset isolates the unique maximal element. Thus, exactly $\\lceil \\log_3(8) \\rceil = 2$ weighings.",
                        "key_points": [
                            "Information theoretic lower bound: $3^k$ states for a ternary comparator",
                            "$\\lceil \\log_3(8) \\rceil = 2$ weighings",
                            "Optimal partition: $3 + 3 + 2$",
                        ],
                        "why_it_works": "Shows mathematical rigor and knowledge of algorithmic complexity bounds.",
                        "common_mistakes": ["Failing to mention the ternary nature of the scale"],
                        "personalization_tips": "Relate this to ternary search algorithms in computer science.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "From an algorithmic perspective, this is a Ternary Search over an array of 8 elements. While binary search divides by 2 on a 2-way comparator, a balance scale provides a 3-way branching factor {-1, 0, +1}. The decision tree depth required to resolve 8 leaves with branching factor 3 is $\\lceil \\log_3 8 \\rceil = 2$. By dividing the search space into $|A|=3, |B|=3, |C|=2$, the first comparison prunes the candidate space from 8 down to at most 3. The second comparison between two elements from the remaining set prunes the space to exactly 1. Complexity is $O(\\log_3 N)$ with depth 2.",
                        "key_points": [
                            "Ternary Search decision tree with branching factor 3",
                            "Decision tree depth $\\lceil \\log_3 N \\rceil$",
                            "Pruning candidates from 8 to 3, then 3 to 1",
                        ],
                        "why_it_works": "Translates a physical riddle into a computer science decision tree.",
                        "common_mistakes": ["Treating the scale as a binary comparator"],
                        "personalization_tips": "Mention how ternary search applies to unimodal peak finding in arrays.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "The answer is just 2 weighings! Here is the easy way to do it:\nDivide the 8 balls into three piles: 3 balls, 3 balls, and 2 balls.\nFor your first weighing, put 3 balls on the left side and 3 balls on the right side. Leave the other 2 balls on the table.\nIf the scale balances flat, you know the heavy ball is one of the 2 on the table! Just weigh those two against each other in weighing number 2, and the heavier side drops.\nIf the scale tips to one side during the first weighing, you know the heavy ball is in that pile of 3. For weighing number 2, take two of those balls and put one on each side. If one drops, that's your ball! If they balance flat, the ball you left on the table is the heavy one. Either way, only 2 weighings are needed.",
                        "key_points": [
                            "Simple 3-pile concept (3, 3, and 2)",
                            "Clear explanation of what to do if it balances or tips",
                            "Friendly, confident conversational English",
                        ],
                        "why_it_works": "Super clear, crisp, and anyone can understand it instantly.",
                        "common_mistakes": ["Getting tongue-tied while describing the second weighing"],
                        "personalization_tips": "Use small hand gestures to show left and right pans.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "The objective is to minimize measurement cycles under a 3-state evaluation mechanism. Standard binary partitioning requires three cycles. By optimizing for the ternary capacity of a balance scale, we group the sample into three cohorts: 3, 3, and 2. The initial evaluation phase immediately isolates the defect to a subset of three or fewer units. The secondary calibration phase resolves the individual anomalous unit definitively. Total required cycles: 2.",
                        "key_points": [
                            "Optimization under a 3-state evaluation mechanism",
                            "Eliminating suboptimal binary partitioning in favor of ternary efficiency",
                        ],
                        "why_it_works": "Crisp, concise, and structured delivery.",
                        "common_mistakes": ["Using overly complex words without clearly stating the groups"],
                        "personalization_tips": "Deliver with steady, confident pacing.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "When I first heard this puzzle in our campus aptitude training, I instinctively thought of splitting it 4 and 4, which takes 3 weighings. But our mentor showed us that because a balance scale can balance evenly, you actually have three clues, not two! By splitting into 3, 3, and 2, you can solve it in just 2 weighings. That puzzle taught me not to default to binary thinking when a problem has more states available.",
                        "key_points": [
                            "Relatable learning experience from campus aptitude prep",
                            "Realizing that balance scales have 3 states instead of 2",
                            "Insight: avoiding defaulting to binary thinking",
                        ],
                        "why_it_works": "Shows coachability, genuine learning journey, and humility.",
                        "common_mistakes": ["Claiming you knew the ternary answer immediately without help"],
                        "personalization_tips": "Mention your campus aptitude training sessions.",
                    },
                },
            },

            # =========================================================================
            # PUZZLE 4: 4 PEOPLE CROSSING A BRIDGE AT NIGHT (17 MINUTES)
            # =========================================================================
            {
                "text": "Puzzle: Four people need to cross a narrow bridge at night with only 1 torch. At most two people can cross at a time, moving at the pace of the slower person. The torch must be carried back and forth (no throwing). Their crossing speeds are: Person A (1 min), Person B (2 mins), Person C (5 mins), and Person D (10 mins). How can all four people cross the bridge in exactly 17 minutes?",
                "slug": "puzzle-4-people-bridge-crossing-torch-17-minutes",
                "category": "puzzles-analytical-riddles",
                "role": None,
                "company": comps.get("tcs"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "The puzzle seems impossible if you use the fastest person (A) to escort everyone back and forth, because: A & D cross (10m), A returns (1m), A & C cross (5m), A returns (1m), A & B cross (2m) = 19 minutes (too slow!).\n\nThe breakthrough insight is to send the two slowest people—C (5 mins) and D (10 mins)—across TOGETHER so their slow times overlap and are absorbed into a single 10-minute trip!\n\nHere is the exact 17-minute schedule:\n1. Step 1: Person A (1) and Person B (2) cross together -> 2 minutes elapsed. (Both A & B are now on the other side).\n2. Step 2: Person A (1) runs back with the torch -> 1 minute elapsed. (Total: 3 minutes).\n3. Step 3: Now send the two slowest people, Person C (5) and Person D (10), across together -> 10 minutes elapsed. (Total: 13 minutes. Both C & D are now on the other side).\n4. Step 4: Person B (2), who was waiting on the other side, carries the torch back -> 2 minutes elapsed. (Total: 15 minutes).\n5. Step 5: Person A (1) and Person B (2) cross together for the final time -> 2 minutes elapsed. (Total: 17 minutes!).\nAll four people have safely crossed in exactly 17 minutes.",
                        "key_points": [
                            "Core insight: Sending the two slowest people (5 and 10) together to overlap their time",
                            "Step 1: A (1) & B (2) cross -> 2m (Total: 2m)",
                            "Step 2: A (1) returns -> 1m (Total: 3m)",
                            "Step 3: C (5) & D (10) cross together -> 10m (Total: 13m)",
                            "Step 4: B (2) returns -> 2m (Total: 15m)",
                            "Step 5: A (1) & B (2) cross together -> 2m (Total: 17m)",
                        ],
                        "why_it_works": "This is one of the most celebrated aptitude puzzles in tech interviews. It tests whether you can break out of greedy optimization (using A as an escort) and find the non-intuitive synergy of pairing the two slowest resources.",
                        "common_mistakes": [
                            "Greedy approach: Using Person A for every return trip (results in 19 minutes)",
                            "Saying 'throw the torch across' (violates constraints)",
                            "Forgetting that Person B returns with the torch in Step 4, not Person A",
                        ],
                        "personalization_tips": "Write the timeline: 2 + 1 + 10 + 2 + 2 = 17 on paper during the interview.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": r"This is a classic failure case of the greedy algorithm. A greedy heuristic uses the minimal cost worker ($A=1$) to return the resource (torch), resulting in $\sum \text{slow trips} + \text{returns} = 10 + 1 + 5 + 1 + 2 = 19$ minutes. To achieve the global optimum of 17 minutes, we must bundle the two highest latency bottlenecks ($C=5$ and $D=10$) into a single parallel execution block ($\max(C, D) = 10$). To execute this, we establish a secondary fast carrier ($B=2$) on the destination side in Phase 1 ($A+B=2$, $A=1$ returns; Cost: 3). Phase 2 executes the bundled bottleneck ($C+D=10$; Cost: 13). Phase 3 utilizes carrier $B$ to return the torch ($B=2$; Cost: 15). Phase 4 concludes with the original carrier pair ($A+B=2$; Cost: 17). Global minimum cost: 17 minutes.",
                        "key_points": [
                            "Failure of greedy heuristic vs global optimization",
                            "Bundling the two maximum latency bottlenecks into a single block",
                            "Establishing a secondary carrier on the destination side",
                        ],
                        "why_it_works": "Maps a popular puzzle directly to distributed computing bottleneck scheduling and greedy failure modes.",
                        "common_mistakes": ["Rambling without highlighting why the greedy strategy fails"],
                        "personalization_tips": "Compare this to batch processing in data engineering pipelines.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": r"We can model this as a state-space shortest path problem on an undirected weighted graph where each state is a tuple (Left_Bank, Right_Bank, Torch_Position). The naive Dijkstra / Greedy approach of always dispatching the minimum-cost node $A$ for returns yields 19. The optimal path requires state transitions that group the two highest weights $\{5, 10\}$ into a single edge traversal: State $(ABCD, \emptyset, L) \xrightarrow{A, B} (CD, AB, R) [2] \xrightarrow{A} (ACD, B, L) [1] \xrightarrow{C, D} (A, BCD, R) [10] \xrightarrow{B} (AB, CD, L) [2] \xrightarrow{A, B} (\emptyset, ABCD, R) [2]$. The cumulative edge weight is $2 + 1 + 10 + 2 + 2 = 17$.",
                        "key_points": [
                            "State-space graph traversal model",
                            "State tuple representation (Left, Right, Torch)",
                            "Edge transition weights summing to 17",
                        ],
                        "why_it_works": "Proves deep computer science abstraction capability.",
                        "common_mistakes": ["Miscalculating edge weights"],
                        "personalization_tips": "Mention graph search algorithms like BFS or Dijkstra.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "The trick to solving this in 17 minutes is: never make the two slowest people walk separately! If the 10-minute person and the 5-minute person walk separately, they waste 15 minutes by themselves. But if they walk together, it only takes 10 minutes total!\nHere is the plan:\n1. First, the two fastest people (1 min and 2 min) cross together. (Takes 2 mins).\n2. The 1-minute person runs back with the torch. (Takes 1 min -> Total: 3 mins).\n3. Now, the two slowest people (5 min and 10 min) walk across together. (Takes 10 mins -> Total: 13 mins).\n4. The 2-minute person, who was waiting on the other side, brings the torch back. (Takes 2 mins -> Total: 15 mins).\n5. Finally, the two fastest people (1 min and 2 min) cross together again. (Takes 2 mins -> Total: 17 mins!).\nEveryone is across safely in exactly 17 minutes.",
                        "key_points": [
                            "Core trick: grouping the two slowest people together",
                            "Clear 5-step breakdown that is easy to follow",
                            "Math check: 2 + 1 + 10 + 2 + 2 = 17",
                        ],
                        "why_it_works": "Clear, friendly, and memorable.",
                        "common_mistakes": ["Forgetting who brings the torch back in step 4"],
                        "personalization_tips": "Deliver with enthusiasm when explaining the 'trick'.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "This problem illustrates operational bottleneck optimization. The intuitive approach—relying solely on the most agile resource for logistics—fails due to recurring transit overhead. The optimal protocol isolates the primary operational delay by coupling the two slowest entities into a single concurrent cycle. By pre-positioning a secondary courier, the logistics loop is closed without re-engaging the primary bottlenecks. The resulting execution timeline achieves the objective in precisely 17 minutes.",
                        "key_points": [
                            "Operational bottleneck coupling",
                            "Pre-positioning a secondary courier to avoid transit overhead",
                        ],
                        "why_it_works": "Translates puzzle logic into operational efficiency principles.",
                        "common_mistakes": ["Using abstract words without stating the sequence"],
                        "personalization_tips": "Keep the summary tight and confident.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "This is one of my favorite placement puzzles. When I first tried solving it, I kept getting 19 minutes because I kept using the 1-minute person to bring the torch back every time. Then I realized that if the 5-minute and 10-minute people walk together, you save 5 whole minutes! Sending the 1 and 2 minute people first so the 2-minute person is ready to bring the torch back later was the 'aha!' moment. It taught me that sometimes the most obvious solution isn't the most efficient one.",
                        "key_points": [
                            "Shares the initial 19-minute mistake and the 'aha!' breakthrough",
                            "Understanding the synergy of coupling slow resources",
                            "Humble and enthusiastic problem solver",
                        ],
                        "why_it_works": "Shows natural problem-solving curiosity and learning from initial attempts.",
                        "common_mistakes": ["Sounding like you memorized the sequence without understanding why"],
                        "personalization_tips": "Mention how you solve puzzles with your peers in college.",
                    },
                },
            },

            # =========================================================================
            # CRITICAL TECH 4: AUTOMATED UNIT TESTS VS FEATURE DELIVERY SPEED
            # =========================================================================
            {
                "text": "How do you balance the pressure to deliver features quickly against the engineering discipline of writing automated tests?",
                "slug": "unit-tests-versus-feature-delivery-speed",
                "category": "critical-engineering-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("swiggy"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": "I like the analogy that tests are like brakes on a race car: brakes aren't there just to slow you down; they are there so you can drive fast with confidence without crashing into the wall. Early in college, I thought skipping tests made me faster. But I found that I spent twice as much time manually clicking buttons, re-testing login forms, and debugging regressions every time I changed one line of code. My approach is pragmatic: for critical business paths—like payments, authentication, and core database writes—automated unit and integration tests are non-negotiable. For secondary UI styling or experimental features, I write lighter smoke tests. Writing good tests upfront actually accelerates delivery because it gives the team the confidence to deploy without fear.",
                        "key_points": [
                            "Race car brakes analogy: tests allow you to go fast safely",
                            "Realizes manual testing takes twice as long in the long run",
                            "Risk-weighted testing: automated tests for critical flows (auth/payments), lighter tests for UI",
                        ],
                        "why_it_works": "Proves you are not an inexperienced coder who views tests as a chore. Demonstrates respect for production uptime and velocity.",
                        "common_mistakes": [
                            "Saying 'I never write tests if the deadline is tight'",
                            "Saying 'I insist on 100% test coverage for every single line of code' (dogmatic and impractical)",
                            "Treating testing as something only QA should do",
                        ],
                        "personalization_tips": "Mention a project where a regression broke an old feature until you wrote an automated test.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": "In production engineering, speed without testing is an illusion—it is simply borrowing time from the future with high interest called 'unplanned outage firefighting'. I practice 'risk-calibrated test pyramids'. Instead of chasing vanity metrics like 100% line coverage with fragile, over-mocked unit tests, I focus on high-leverage integration tests that validate critical contract boundaries and state mutations. A single integration test that exercises the API endpoint against a containerized database provides 80% regression confidence in 20% of the time. When business urgency is high, we scope tests around critical user journeys and financial flows, while flagging non-critical paths with observability metrics and feature toggles. This protects time-to-market while safeguarding system stability.",
                        "key_points": [
                            "Speed without testing is borrowing time from future outages",
                            "High-leverage integration tests over fragile, over-mocked unit tests",
                            "Pragmatic test pyramids and feature toggles under business urgency",
                        ],
                        "why_it_works": "Strikes the exact balance engineering managers and VPs look for: velocity without recklessness.",
                        "common_mistakes": ["Over-mocking unit tests that pass in CI but fail in production"],
                        "personalization_tips": "Mention using Testcontainers or Docker Compose for integration testing.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": "My philosophy centers on maximizing test ROI (Return on Investment). Writing brittle unit tests that assert implementation details creates refactoring friction and slows teams down. Instead, I focus on behavioral testing: testing inputs against expected outputs at domain boundaries. I prioritize three tiers: 1. Core domain logic and mathematical calculations (pure unit tests with 100% boundary coverage); 2. Critical I/O and transactional boundaries (integration tests using ephemeral databases); 3. Smoke tests for deployment verification. Automating this in CI/CD with parallel test runners ensures that a 200-test suite executes in under two minutes, eliminating developer wait time while catching regressions before merge.",
                        "key_points": [
                            "Test ROI: testing behavior, not implementation details",
                            "Pure unit tests for business logic + ephemeral DB integration tests",
                            "Parallel CI/CD test runners keeping build times under 2 minutes",
                        ],
                        "why_it_works": "Shows deep technical execution: fast test suites in CI, zero refactoring friction.",
                        "common_mistakes": ["Allowing CI test suites to balloon into 30-minute bottlenecks"],
                        "personalization_tips": "Mention GitHub Actions or GitLab CI parallelization.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": "If you don't write tests to save time, you end up wasting much more time later fixing bugs that crash in front of customers. It is like building a house without checking if the walls are straight—it looks fast at first, but it collapses later. I always write automated tests for the most important parts of the app, like logins, payments, and data saves. Once those are tested, I know our main system won't break, and the team can release new features quickly and safely.",
                        "key_points": [
                            "House building analogy",
                            "Automated tests protect main features (login, payment, data saves)",
                            "Gives the team confidence to release quickly",
                        ],
                        "why_it_works": "Clear, grounded, and shows practical common sense.",
                        "common_mistakes": ["Using complicated test terminology incorrectly"],
                        "personalization_tips": "Share how testing helped you feel relaxed before a project submission.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": "Automated testing is not a counterweight to delivery velocity; it is the foundation of sustainable velocity. Without automated verification, regression testing costs grow exponentially with every feature added, eventually grinding delivery to a halt. I advocate for quality-engineered delivery: defining acceptance criteria upfront, maintaining automated smoke tests on critical revenue streams, and managing technical debt transparently on sprint backlogs. This ensures that organizational speed today does not compromise operational reliability tomorrow.",
                        "key_points": [
                            "Sustainable velocity vs exponential regression cost",
                            "Acceptance criteria upfront and revenue-stream smoke tests",
                            "Transparent technical debt backlog management",
                        ],
                        "why_it_works": "Shows strategic understanding of software maintenance costs and business longevity.",
                        "common_mistakes": ["Treating tests as an optional academic exercise"],
                        "personalization_tips": "Mention team sprint planning and quality gates.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": "When I started my first internship, I wanted to impress my team by finishing tickets as fast as possible, so I skipped writing tests. On my third PR, my code broke an existing user filter on staging, and it took our senior engineer two hours to help me roll it back. That day, my mentor showed me how writing just two integration tests would have caught the bug in five seconds. Since then, I never consider a feature 'done' until I have written tests verifying both the happy path and common edge cases. It made me a much more dependable junior developer.",
                        "key_points": [
                            "Honest, humble story of breaking staging and learning from it",
                            "Realizes a feature is not 'done' until tests verify happy path and edge cases",
                            "Evolved into a dependable developer",
                        ],
                        "why_it_works": "Every engineering manager has seen an intern break staging. Acknowledging it with a genuine lesson in testing is gold.",
                        "common_mistakes": ["Claiming you have never broken anything in code"],
                        "personalization_tips": "Share a real debugging experience from your own projects.",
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
                f"Successfully seeded Batch 2: {total_questions} verified questions with {total_answers} realistic human-like answer versions!"
            )
        )
