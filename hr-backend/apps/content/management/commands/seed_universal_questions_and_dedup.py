"""
Deduplicate existing questions into Master Questions + QuestionMappings,
and seed comprehensive Universal Questions across Aptitude, Technical (CS + Core Engg + Cloud/AI/Security),
System Design, and HR/Salary/Switching rounds with simple spoken English & keywords.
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
    Resource,
    ContentStatus,
    AnswerProfile,
    DifficultyLevel,
    InterviewRound,
    OccurrenceType,
)
from apps.content.deduplication import (
    normalize_question_text,
    find_matching_master_question,
    upsert_master_question_with_mapping,
    is_company_intent_specific,
)


UNIVERSAL_QUESTIONS = [
    # ==================== A. HR (Switching, Salary, Notice Period, Unknowns) ====================
    {
        "text": "Why are you looking to switch jobs right now?",
        "category": "career-goals-fit",
        "subcategory": "Job Switching",
        "interview_round": InterviewRound.HR,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "experienced",
        "companies": ["google", "microsoft", "amazon", "tcs", "infosys", "accenture", "deloitte", "goldman-sachs"],
        "roles": ["sde-backend", "product-manager", "data-analyst", "cloud-devops"],
        "keywords": ["growth", "ownership", "scale", "learning", "grateful"],
        "fresher": "• Direct Reason: I am looking for a role where I can learn on real production projects and grow steadily.\n• Positive Framing: My current learning has given me a strong base, and now I want bigger challenges.\n• Fit: This role matches the exact skills I want to build next.",
        "experienced": "• Positive Exit: I am grateful for the 2 years in my current team, where I owned core backend modules.\n• Growth Reason: Now I want to work on larger scale systems and take on deeper technical ownership.\n• Why Here: Your team's focus on distributed reliability matches my next career step.",
        "speaking_guidance": "Never complain about your manager, pay, or old company. Keep it 100% forward-looking in 3 short sentences.",
        "follow_ups": ["What did you like most about your current team?", "Have you discussed growth with your manager?"],
    },
    {
        "text": "What are your salary expectations?",
        "category": "career-goals-fit",
        "subcategory": "Salary Negotiation",
        "interview_round": InterviewRound.HR,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "both",
        "companies": ["tcs", "infosys", "wipro", "accenture", "cognizant", "flipkart", "razorpay", "bosch"],
        "roles": ["sde-backend", "graduate-engineer-trainee", "data-analyst", "qa-sdet"],
        "keywords": ["standard band", "market range", "value", "learning", "flexible"],
        "fresher": "• Honest Stand: As a fresher, learning and good project work come first.\n• Standard Range: I am happy with your company's standard entry-level package.\n• Long-Term View: I want to grow my pay by adding real skills and delivering good work.",
        "experienced": "• Market Range: Based on my skills and market benchmarks for this role, I am looking at a range around [X–Y LPA].\n• Flexibility: I am open to discussing the full package including fixed pay, bonus, and growth.\n• Value Focus: My priority is finding the right team where I can deliver strong impact.",
        "speaking_guidance": "Never quote an exact single number out of thin air. For freshers, accept standard bands; for experienced, give a researched range.",
        "follow_ups": ["What is your current CTC and breakdown?", "Are you holding any other offers?"],
    },
    {
        "text": "What is your notice period and is it negotiable?",
        "category": "work-ethic-relocation",
        "subcategory": "Notice Period",
        "interview_round": InterviewRound.HR,
        "difficulty": DifficultyLevel.EASY,
        "experience_level": "experienced",
        "companies": ["tcs", "infosys", "wipro", "hcltech", "accenture", "capgemini", "bosch", "siemens"],
        "roles": ["sde-backend", "cloud-devops", "embedded-engineer", "qa-sdet"],
        "keywords": ["handover", "transparent", "official policy", "buyout", "earliest release"],
        "fresher": "• Immediate Availability: Since I am a final-year student / recent graduate, I can join immediately as per your onboarding schedule.\n• Readiness: All my academic documents are ready for verification.",
        "experienced": "• Clear Timeline: My official notice period is [60/90] days.\n• Honest Effort: Once I get the offer, I will complete a clean handover and politely request an early release if my project allows.\n• Transparency: I want to leave my current team on good terms while joining you as early as possible.",
        "speaking_guidance": "Be 100% honest about your notice period. Never promise an early release you cannot guarantee.",
        "follow_ups": ["Does your current company allow notice buyout?", "When is your earliest possible joining date?"],
    },
    {
        "text": "What do you do if an interviewer asks a technical question you do not know?",
        "category": "personal-background",
        "subcategory": "Handling Unknowns",
        "interview_round": InterviewRound.HR,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "both",
        "companies": ["google", "amazon", "microsoft", "tcs", "infosys", "zoho", "volvo-group"],
        "roles": ["sde-backend", "graduate-engineer-trainee", "embedded-engineer", "consulting"],
        "keywords": ["honest", "never bluff", "related concept", "willing to learn"],
        "fresher": "• Be Honest: I say clearly, 'I am not sure about the exact answer right now.'\n• Show Thinking: If I know a related concept, I share how I would approach or look it up.\n• Follow Through: I never guess or bluff—I note it down and learn it right after the interview.",
        "experienced": "• Direct Honesty: I admit the gap upfront instead of wasting time guessing.\n• First Principles: I walk through what I do know around the problem and how I would verify the exact fix in docs.\n• Ownership: In real production work, knowing what you don't know prevents costly mistakes.",
        "speaking_guidance": "Saying 'I don't know, but here is how I'd think about it' builds huge trust. Bluffing destroys credibility instantly.",
        "follow_ups": ["Tell me about a time you had to learn something completely new fast."],
    },

    # ==================== B. APTITUDE (Quant, Logical, Verbal, DI) ====================
    {
        "text": "A shopkeeper marks an item 40% above cost price and gives a 20% discount. What is the net profit percentage?",
        "category": "aptitude-reasoning",
        "subcategory": "Profit and Loss",
        "interview_round": InterviewRound.APTITUDE,
        "difficulty": DifficultyLevel.EASY,
        "experience_level": "fresher",
        "companies": ["tcs", "infosys", "wipro", "accenture", "cognizant", "capgemini", "deloitte"],
        "roles": ["graduate-engineer-trainee", "business-analyst-apm", "data-analyst"],
        "keywords": ["base 100", "marked price", "successive percentage", "12% profit"],
        "fresher": "• Assume CP = 100: Marked Price becomes 140 (+40%).\n• Apply 20% Discount: 20% of 140 = 28, so Selling Price = 140 - 28 = 112.\n• Profit %: Since SP is 112 on CP 100, the net profit is 12%.",
        "experienced": "• Formula Shortcut: Net change = a + b + (ab)/100 = 40 - 20 + (40 × -20)/100 = 20 - 8 = +12%.\n• Sanity Check: Base 100 → 140 → 140 × 0.8 = 112 → 12% profit.",
        "faster_approach": "Use successive percentage formula: a + b + (ab/100) = +40 - 20 - 8 = +12% in 3 seconds.",
        "speaking_guidance": "Always assume Cost Price = 100 when explaining aloud—it avoids fractions and keeps listeners following.",
        "follow_ups": ["What discount gives 0% profit on a 40% markup? (Answer: 28.57%)"],
    },
    {
        "text": "Pipe A can fill a tank in 12 hours and Pipe B can fill it in 15 hours. If both are opened together, how long will they take?",
        "category": "aptitude-reasoning",
        "subcategory": "Time and Work",
        "interview_round": InterviewRound.APTITUDE,
        "difficulty": DifficultyLevel.EASY,
        "experience_level": "fresher",
        "companies": ["tcs", "infosys", "wipro", "hcltech", "tech-mahindra", "lnt"],
        "roles": ["graduate-engineer-trainee", "mechanical-engineer", "sde-backend"],
        "keywords": ["LCM method", "efficiency", "units per hour", "6 hours 40 mins"],
        "fresher": "• Take LCM: Let total tank capacity = LCM(12, 15) = 60 units.\n• Find Speeds: Pipe A fills 60/12 = 5 units/hr. Pipe B fills 60/15 = 4 units/hr.\n• Combined Time: Together they fill 5 + 4 = 9 units/hr. Time = 60 / 9 = 6.67 hours (6 hours 40 minutes).",
        "experienced": "• LCM Method: Capacity = 60 units. Combined rate = 5 + 4 = 9 units/hr. Time = 60/9 = 6 hours 40 minutes.\n• Quick Check: Two 12-hr pipes take 6 hrs; two 15-hr pipes take 7.5 hrs—so 6h 40m is right in between.",
        "faster_approach": "Use (A × B) / (A + B) = (12 × 15) / (12 + 15) = 180 / 27 = 20 / 3 = 6 hrs 40 mins.",
        "speaking_guidance": "Use the LCM unit method instead of 1/12 + 1/15 fractions—it prevents arithmetic slips under time pressure.",
        "follow_ups": ["What if a third leak pipe empties the tank in 20 hours?"],
    },
    {
        "text": "A train 150 m long passes a pole in 15 seconds and another train of the same length coming from the opposite direction in 12 seconds. What is the speed of the second train?",
        "category": "aptitude-reasoning",
        "subcategory": "Time, Speed and Distance",
        "interview_round": InterviewRound.APTITUDE,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "fresher",
        "companies": ["tcs", "infosys", "wipro", "cognizant", "accenture", "tata-motors"],
        "roles": ["graduate-engineer-trainee", "operations-manager", "data-analyst"],
        "keywords": ["relative speed", "m/s to km/h", "18/5", "54 km/h"],
        "fresher": "• First Train Speed: 150 m / 15 s = 10 m/s.\n• Combined Relative Speed: Total distance = 150 + 150 = 300 m in 12 s → 300 / 12 = 25 m/s.\n• Second Train Speed: 25 - 10 = 15 m/s. Multiply by 18/5 = 54 km/h.",
        "experienced": "• Relative Motion: Speed 1 = 150/15 = 10 m/s. Opposite-direction sum = 300/12 = 25 m/s.\n• Result: Speed 2 = 15 m/s = 54 km/h.",
        "faster_approach": "Stay in m/s until the very last step, then multiply by 18/5 once.",
        "speaking_guidance": "State the units clearly (meters and seconds first, then convert to km/h at the end).",
        "follow_ups": ["How long would they take if moving in the same direction?"],
    },
    {
        "text": "In how many ways can the letters of the word 'LEADER' be arranged?",
        "category": "aptitude-reasoning",
        "subcategory": "Permutations and Combinations",
        "interview_round": InterviewRound.APTITUDE,
        "difficulty": DifficultyLevel.EASY,
        "experience_level": "fresher",
        "companies": ["tcs", "infosys", "wipro", "capgemini", "goldman-sachs"],
        "roles": ["sde-backend", "data-analyst", "graduate-engineer-trainee"],
        "keywords": ["factorial", "repeated letters", "6! / 2!", "360"],
        "fresher": "• Count Letters: 'LEADER' has 6 letters total.\n• Spot Repeats: The letter 'E' appears twice; all other letters appear once.\n• Calculate: 6! / 2! = 720 / 2 = 360 ways.",
        "experienced": "• Formula: n! / (p! q! ...) = 6! / 2! = 720 / 2 = 360 unique arrangements.",
        "faster_approach": "Remember 5! = 120, 6! = 720, divide by 2! for the repeated 'E' → 360.",
        "speaking_guidance": "Always scan for repeated letters first before calculating factorials.",
        "follow_ups": ["How many ways if all vowels must stay together?"],
    },
    {
        "text": "All pens are books. Some books are pencils. Conclusions: (I) Some pens are pencils. (II) Some books are pens. Which conclusion follows?",
        "category": "aptitude-reasoning",
        "subcategory": "Syllogisms & Logical Reasoning",
        "interview_round": InterviewRound.APTITUDE,
        "difficulty": DifficultyLevel.EASY,
        "experience_level": "fresher",
        "companies": ["infosys", "tcs", "wipro", "accenture", "capgemini", "deloitte"],
        "roles": ["graduate-engineer-trainee", "business-analyst-apm", "consulting"],
        "keywords": ["Venn diagram", "definite conclusion", "only II follows"],
        "fresher": "• Draw Venn Diagram: 'All pens are books' puts the Pens circle inside the Books circle.\n• Check (I): 'Some books are pencils' might not touch the Pens circle, so (I) is not certain.\n• Check (II): Since all pens are inside books, 'Some books are pens' is definitely true. Only Conclusion II follows.",
        "experienced": "• Logic Rule: 'All A are B' always implies 'Some B are A'. No direct link is given between Pens and Pencils.\n• Answer: Only Conclusion II follows.",
        "faster_approach": "If no direct overlap is forced between outer/inner subsets, never assume 'Some' holds.",
        "speaking_guidance": "Say 'Conclusion I is only a possibility, not a certainty'—that shows crisp logical reasoning.",
        "follow_ups": ["What if the statement said 'No pencil is a book'?"],
    },

    # ==================== D. TECHNICAL INTERVIEWS (CS, System Design, Cloud, AI, Security, Core) ====================
    {
        "text": "What is the difference between a Process and a Thread?",
        "category": "technical-problem-solving",
        "subcategory": "Operating Systems",
        "interview_round": InterviewRound.TECHNICAL,
        "difficulty": DifficultyLevel.EASY,
        "experience_level": "both",
        "companies": ["microsoft", "google", "amazon", "nvidia", "qualcomm", "oracle", "tcs", "infosys"],
        "roles": ["sde-backend", "embedded-engineer", "cloud-devops"],
        "keywords": ["isolated memory", "shared heap", "context switch", "lightweight"],
        "fresher": "• Memory: A process is an independent program with its own isolated memory space. Threads live inside a process and share its heap memory.\n• Speed: Switching between threads is much faster (lightweight) than switching between processes.\n• Crash Impact: If one process crashes, others stay safe; if one thread crashes, it can bring down the whole process.",
        "experienced": "• Isolation vs Sharing: Processes have separate virtual address spaces (requiring IPC like pipes/sockets), while threads share code, data, and open files with separate stacks/registers.\n• Performance: Thread context-switching avoids TLB flushes, making multi-threading ideal for concurrent I/O and CPU tasks.\n• Trade-off: Shared memory requires synchronization (mutexes/locks) to prevent race conditions.",
        "speaking_guidance": "Start with the 1-line contrast (isolated memory vs shared memory), then give a real example like a browser tab vs threads inside a web server.",
        "follow_ups": ["What is a deadlock and what are the 4 conditions for it?", "When would you use multiprocessing over multithreading in Python?"],
    },
    {
        "text": "Explain ACID properties in DBMS with a simple real-world example.",
        "category": "technical-problem-solving",
        "subcategory": "DBMS & SQL",
        "interview_round": InterviewRound.TECHNICAL,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "both",
        "companies": ["oracle", "amazon", "stripe", "razorpay", "phonepe", "tcs", "infosys", "zoho"],
        "roles": ["sde-backend", "data-analyst", "data-scientist", "qa-sdet"],
        "keywords": ["Atomicity", "Consistency", "Isolation", "Durability", "UPI transfer"],
        "fresher": "• Atomicity: All or nothing—in a UPI transfer, debit and credit must both succeed or both roll back.\n• Consistency: Total balance before and after the transaction stays valid under all DB rules.\n• Isolation: Two transfers happening at the same time do not corrupt each other's balance.\n• Durability: Once a transfer succeeds, the record stays saved even if power fails.",
        "experienced": "• Transaction Safety: ACID guarantees reliable state changes in relational databases like PostgreSQL or MySQL.\n• Real Impact: Atomicity uses undo logs to roll back partial writes; Isolation uses locks/MVCC to avoid dirty reads; Durability flushes to WAL (Write-Ahead Log).\n• Trade-off: In distributed systems, strict ACID can add latency, so we balance isolation levels carefully.",
        "speaking_guidance": "Always anchor ACID to a bank/UPI money transfer—every interviewer immediately understands it.",
        "follow_ups": ["What is the difference between clustered and non-clustered indexes?", "Explain SQL JOIN types."],
    },
    {
        "text": "What happens when you type a URL in the browser and press Enter?",
        "category": "technical-problem-solving",
        "subcategory": "Computer Networks",
        "interview_round": InterviewRound.TECHNICAL,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "both",
        "companies": ["google", "cisco", "cloudflare", "amazon", "microsoft", "swiggy", "flipkart"],
        "roles": ["sde-backend", "cloud-devops", "cloud-engineer", "cybersecurity-engineer"],
        "keywords": ["DNS", "TCP handshake", "TLS/HTTPS", "HTTP request", "DOM render"],
        "fresher": "• DNS Lookup: The browser finds the server's IP address using DNS.\n• Connection: It opens a TCP connection and completes a TLS handshake for HTTPS security.\n• Request & Render: It sends an HTTP GET request, gets back HTML/CSS/JS, and renders the page on screen.",
        "experienced": "• Resolution & Transport: Browser checks local/OS cache, resolves DNS to an IP, and sets up TCP + TLS 1.3 (often via CDN/load balancer).\n• Backend Flow: HTTP request hits the reverse proxy/API server, queries cache or DB, and returns a response.\n• Client Rendering: Browser parses HTML into the DOM, applies CSS, runs JS, and paints the UI.",
        "speaking_guidance": "Walk chronologically in 4 clean steps: DNS → TCP/TLS → HTTP → Render. Do not get stuck in one layer for 3 minutes.",
        "follow_ups": ["What is the difference between TCP and UDP?", "How does HTTPS keep data encrypted?"],
    },
    {
        "text": "How would you design a URL Shortener like bit.ly?",
        "category": "technical-problem-solving",
        "subcategory": "System Design (HLD)",
        "interview_round": InterviewRound.SYSTEM_DESIGN,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "experienced",
        "companies": ["google", "amazon", "uber", "atlassian", "flipkart", "swiggy", "razorpay"],
        "roles": ["sde-backend", "cloud-engineer", "cloud-devops"],
        "keywords": ["Base62", "read-heavy", "Redis cache", "301 vs 302", "sharding"],
        "fresher": "• Core Idea: Take a long URL, generate a short 7-character code (Base62: a-z, A-Z, 0-9), and save both in a database.\n• Redirect: When someone visits the short link, look up the long URL and redirect them.\n• Speed: Use a fast cache like Redis for popular links so we don't hit the database every time.",
        "experienced": "• Requirements: Read-heavy system (100:1 read/write). Need low-latency redirects and unique short codes.\n• Encoding & Storage: Generate a unique ID (or counter/hash) and Base62-encode to 7 chars (~3.5 trillion combinations). Store in a key-value/NoSQL or sharded SQL DB.\n• Scaling: Put Redis in front for hot URLs, use a load balancer, and return HTTP 302 if we need click analytics (301 for browser caching).",
        "speaking_guidance": "Always follow 4 steps in System Design: Clarify scale → API & DB schema → Core flow → Caching & bottlenecks.",
        "follow_ups": ["How do you handle hash collisions?", "301 vs 302 redirect—which should you pick for analytics?"],
    },
    {
        "text": "What is the difference between Overfitting and Underfitting in Machine Learning, and how do you fix overfitting?",
        "category": "technical-problem-solving",
        "subcategory": "AI & Machine Learning",
        "interview_round": InterviewRound.TECHNICAL,
        "difficulty": DifficultyLevel.EASY,
        "experience_level": "both",
        "companies": ["google", "meta", "nvidia", "amazon", "microsoft", "databricks", "swiggy"],
        "roles": ["ml-engineer", "data-scientist", "research-and-development"],
        "keywords": ["high variance", "high bias", "regularization", "cross-validation", "dropout"],
        "fresher": "• Underfitting (High Bias): The model is too simple and performs poorly on both training and test data.\n• Overfitting (High Variance): The model memorizes training data (great train score, bad test score).\n• Fixes: Add more training data, use cross-validation, apply L1/L2 regularization, or use dropout in neural nets.",
        "experienced": "• Bias-Variance Tradeoff: Underfitting fails to capture underlying patterns; overfitting fits noise in the training set.\n• Practical Fixes: In production, I start with k-fold cross-validation, simplify features, tune L1/L2 regularization or tree depth, and use early stopping.\n• Monitoring: Always watch train vs validation loss curves before deploying.",
        "speaking_guidance": "State the train-score vs test-score symptom first—it makes the difference crystal clear in 10 seconds.",
        "follow_ups": ["When do you use Precision vs Recall?", "How does L1 differ from L2 regularization?"],
    },
    {
        "text": "What is SQL Injection and how do you prevent it?",
        "category": "technical-problem-solving",
        "subcategory": "Cybersecurity",
        "interview_round": InterviewRound.TECHNICAL,
        "difficulty": DifficultyLevel.EASY,
        "experience_level": "both",
        "companies": ["cisco", "stripe", "paypal", "visa", "razorpay", "infosys", "tcs"],
        "roles": ["cybersecurity-engineer", "sde-backend", "qa-sdet"],
        "keywords": ["parameterized queries", "prepared statements", "ORM", "input validation", "OWASP"],
        "fresher": "• What It Is: An attacker types SQL commands into an input box (like a login form) to trick the database into running unauthorized queries.\n• Main Fix: Always use parameterized queries (prepared statements) or a safe ORM so user input is treated strictly as data, never as SQL code.\n• Extra Layer: Validate inputs and give the database user only minimum needed permissions.",
        "experienced": "• Risk: Unsanitized string concatenation lets attackers bypass auth, dump tables, or drop data (OWASP Top 10).\n• Prevention: Enforce parameterized queries/prepared statements across every DB layer, use least-privilege DB accounts, and run static security checks in CI.\n• Defense in Depth: Never return raw DB error stacks to the client.",
        "speaking_guidance": "Say 'prepared statements / parameterized queries' right away—do not say 'just filter quotes' (that's incomplete!).",
        "follow_ups": ["What is the difference between XSS and CSRF?", "Hashing vs Encryption—when do you use each?"],
    },
    {
        "text": "What is the 'volatile' keyword in Embedded C, and when must you use it?",
        "category": "technical-problem-solving",
        "subcategory": "Embedded Systems",
        "interview_round": InterviewRound.TECHNICAL,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "both",
        "companies": ["bosch", "continental", "qualcomm", "nvidia", "intel", "volvo-group", "mercedes-benz", "tata-motors"],
        "roles": ["embedded-engineer", "electrical-engineer", "research-and-development"],
        "keywords": ["compiler optimization", "hardware register", "ISR", "memory read"],
        "fresher": "• Purpose: 'volatile' tells the C compiler not to cache a variable in a CPU register—always read it fresh from memory.\n• When to Use: Whenever a value can change outside normal code flow, such as hardware status registers, flags updated inside an Interrupt Service Routine (ISR), or shared variables in an RTOS.",
        "experienced": "• Compiler Behavior: Without 'volatile', -O2 optimization may optimize away a polling loop like while(flag == 0) by caching 'flag' in a register.\n• Use Cases: Memory-mapped peripheral registers, ISR-modified globals, and multi-thread shared flags (noting volatile alone does not guarantee atomicity).",
        "speaking_guidance": "Mention 'compiler optimization' and give the ISR flag example—that immediately proves hands-on firmware knowledge.",
        "follow_ups": ["Can a variable be both const and volatile?", "Compare SPI, I2C, and CAN protocols."],
    },
    {
        "text": "What is the difference between GD&T and standard tolerances, and why does it matter in manufacturing?",
        "category": "technical-problem-solving",
        "subcategory": "Mechanical & Design Engineering",
        "interview_round": InterviewRound.TECHNICAL,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "both",
        "companies": ["volvo-group", "tata-motors", "mahindra", "bosch", "siemens", "lnt", "mercedes-benz"],
        "roles": ["design-engineer", "mechanical-engineer", "graduate-engineer-trainee"],
        "keywords": ["datums", "true position", "interchangeability", "DFM", "cost"],
        "fresher": "• Standard Tolerance: Only controls basic size (± limits), which can still let parts warp or misalign during assembly.\n• GD&T: Geometric Dimensioning and Tolerancing controls exact form, orientation, and position relative to datums.\n• Why It Matters: It ensures parts fit together cleanly across suppliers while avoiding unnecessarily tight, expensive machining.",
        "experienced": "• Functional Intent: GD&T communicates how a part mates and functions in assembly using datums and tolerance zones (like circular true position, giving 57% more usable area than square limits).\n• Cost & Quality: Prevents assembly failures on the line and cuts scrap by only tightening tolerances where function demands it.",
        "speaking_guidance": "Keep it practical: link GD&T to 'parts fitting together smoothly' and 'reducing manufacturing cost'.",
        "follow_ups": ["What is the difference between DFM and DFA?", "Explain Maximum Material Condition (MMC)."],
    },
    {
        "text": "What is Power Factor, why is low power factor a problem, and how do you improve it?",
        "category": "technical-problem-solving",
        "subcategory": "Electrical Engineering",
        "interview_round": InterviewRound.TECHNICAL,
        "difficulty": DifficultyLevel.EASY,
        "experience_level": "both",
        "companies": ["abb", "schneider-electric", "siemens", "honeywell", "lnt", "tata-motors"],
        "roles": ["electrical-engineer", "graduate-engineer-trainee", "operations-manager"],
        "keywords": ["real power", "apparent power", "cos phi", "capacitor bank", "losses"],
        "fresher": "• Definition: Power factor is the ratio of real working power (kW) to total apparent power (kVA), equal to cos(φ).\n• Problem: Low power factor means higher current is drawn for the same useful work, causing cable heating losses and utility penalties.\n• Fix: Connect capacitor banks in parallel with inductive loads (like motors) to supply reactive power locally.",
        "experienced": "• Engineering Impact: Inductive loads lag current behind voltage, increasing I²R line losses and overloading transformers.\n• Industrial Fix: Install automated APFC (Automatic Power Factor Correction) capacitor banks or synchronous condensers to keep PF close to 0.95–0.99.",
        "speaking_guidance": "Give the simple beer-mug analogy if helpful (useful liquid = kW, foam = reactive power, full mug = kVA) or stick to kW/kVA + capacitor banks.",
        "follow_ups": ["Why are transformers rated in kVA instead of kW?"],
    },
    {
        "text": "How do you prioritize features when engineering time is limited and multiple stakeholders want theirs first?",
        "category": "technical-problem-solving",
        "subcategory": "Product Management & Business Analysis",
        "interview_round": InterviewRound.TECHNICAL,
        "difficulty": DifficultyLevel.MEDIUM,
        "experience_level": "both",
        "companies": ["google", "amazon", "atlassian", "flipkart", "swiggy", "razorpay", "mckinsey", "bcg"],
        "roles": ["product-manager", "business-analyst-apm", "project-manager", "consulting"],
        "keywords": ["RICE", "user impact", "effort", "trade-offs", "data"],
        "fresher": "• Framework: I score requests by user impact versus engineering effort (like the RICE framework: Reach, Impact, Confidence, Effort).\n• Align on Goal: I tie the decision back to our main quarterly metric so it is based on data, not whoever speaks loudest.\n• Communicate: I explain clearly to stakeholders why we are doing X now and when Y will be revisited.",
        "experienced": "• Structured Prioritization: Start from the business/user North Star metric, then evaluate Impact vs Effort, dependencies, and risk.\n• Stakeholder Buy-In: Share the ranked trade-offs transparently with engineering and business leads so everyone sees the 'why'.\n• Iteration: Ship an MVP slice fast, measure real usage, and adjust the roadmap.",
        "speaking_guidance": "Always mention Impact vs Effort and saying 'no' with data, not personal preference.",
        "follow_ups": ["Tell me about a time you had to say no to a senior stakeholder."],
    },
]


class Command(BaseCommand):
    help = "Deduplicate existing questions into Master Questions + QuestionMappings and seed multi-round universal questions."

    @transaction.atomic
    def handle(self, *args, **options):
        today = timezone.now().date()

        # 1. Ensure 'Aptitude & Reasoning' category exists
        apt_cat, _ = Category.objects.get_or_create(
            slug="aptitude-reasoning",
            defaults={
                "name": "Aptitude & Reasoning",
                "description": "Quantitative aptitude, logical reasoning, verbal ability, and data interpretation.",
                "order": 8,
            },
        )

        # 2. Deduplicate existing 250 questions so identical/overlapping HR/behavioral questions
        # are stored ONCE in Master Questions and linked via QuestionMapping!
        self.stdout.write("Running Duplicate Detection across existing questions...")
        all_existing = list(Question.objects.select_related("company", "category", "role").order_by("id"))
        kept_count = 0
        merged_count = 0

        # Ensure every existing question has normalized_text & at least 1 QuestionMapping
        seen_masters = {}
        for q in all_existing:
            norm = normalize_question_text(q.text)
            q.normalized_text = norm

            if q.category.slug == "puzzles-analytical-riddles":
                q.interview_round = InterviewRound.PUZZLE
            elif q.is_star_method:
                q.interview_round = InterviewRound.BEHAVIORAL
            else:
                q.interview_round = InterviewRound.HR

            q.question_type = (
                OccurrenceType.CANDIDATE_REPORTED if q.company else OccurrenceType.INDUSTRY_PRACTICE
            )

            # Check if an earlier kept question is an identical/near-duplicate (excluding company-specific intent)
            matched_master = None
            if not is_company_intent_specific(norm):
                if norm in seen_masters:
                    matched_master = seen_masters[norm]

            if matched_master and matched_master.id != q.id:
                # Merge this duplicate into matched_master via QuestionMapping!
                QuestionMapping.objects.get_or_create(
                    question=matched_master,
                    company=q.company,
                    role=q.role,
                    interview_round=q.interview_round,
                    defaults={
                        "occurrence_type": q.question_type,
                        "last_reported_date": today,
                    },
                )
                # Make matched_master common if linked across multiple companies
                if matched_master.company is not None:
                    QuestionMapping.objects.get_or_create(
                        question=matched_master,
                        company=matched_master.company,
                        role=matched_master.role,
                        interview_round=matched_master.interview_round,
                        defaults={
                            "occurrence_type": matched_master.question_type,
                            "last_reported_date": today,
                        },
                    )
                    matched_master.company = None
                    matched_master.question_type = OccurrenceType.INDUSTRY_PRACTICE
                    matched_master.save(update_fields=["company", "question_type", "updated_at"])

                q.delete()
                merged_count += 1
            else:
                q.save(update_fields=["normalized_text", "interview_round", "question_type"])
                seen_masters[norm] = q
                QuestionMapping.objects.get_or_create(
                    question=q,
                    company=q.company,
                    role=q.role,
                    interview_round=q.interview_round,
                    defaults={
                        "occurrence_type": q.question_type,
                        "last_reported_date": today,
                    },
                )
                kept_count += 1

        self.stdout.write(
            f"Deduplication complete: {kept_count} Master Questions retained, {merged_count} duplicate entries merged via QuestionMapping!"
        )

        # 3. Seed Universal Questions (Aptitude, Technical, System Design, Senior HR)
        cat_map = {c.slug: c for c in Category.objects.all()}
        comp_map = {c.slug: c for c in Company.objects.all()}
        role_map = {r.slug: r for r in Role.objects.all()}
        default_source = Resource.objects.filter(source_name__icontains="CodexPetra").first()

        new_q_count = 0
        for item in UNIVERSAL_QUESTIONS:
            cat = cat_map.get(item["category"]) or apt_cat
            # Create or get Master Question
            master, created = upsert_master_question_with_mapping(
                text=item["text"],
                category=cat,
                subcategory=item.get("subcategory", ""),
                interview_round=item.get("interview_round", InterviewRound.TECHNICAL),
                difficulty=item.get("difficulty", DifficultyLevel.MEDIUM),
                question_type=OccurrenceType.INDUSTRY_PRACTICE,
                experience_level=item.get("experience_level", "both"),
                is_featured=True,
                company=None,
                role=None,
                source=default_source,
            )
            if created:
                new_q_count += 1

            # Map to all listed companies & roles
            for c_slug in item.get("companies", []):
                comp = comp_map.get(c_slug)
                if comp:
                    QuestionMapping.objects.get_or_create(
                        question=master,
                        company=comp,
                        role=None,
                        interview_round=item.get("interview_round", InterviewRound.TECHNICAL),
                        defaults={
                            "source": default_source,
                            "occurrence_type": OccurrenceType.INDUSTRY_PRACTICE,
                            "last_reported_date": today,
                        },
                    )

            for r_slug in item.get("roles", []):
                role = role_map.get(r_slug)
                if role:
                    QuestionMapping.objects.get_or_create(
                        question=master,
                        company=None,
                        role=role,
                        interview_round=item.get("interview_round", InterviewRound.TECHNICAL),
                        defaults={
                            "source": default_source,
                            "occurrence_type": OccurrenceType.INDUSTRY_PRACTICE,
                            "last_reported_date": today,
                        },
                    )

            # Populate all 6 profiles cleanly in simple spoken English
            fresher_text = item["fresher"]
            exp_text = item["experienced"]
            kw = item.get("keywords", [])
            guide = item.get("speaking_guidance", "")
            faster = item.get("faster_approach", "")
            follow_ups = item.get("follow_ups", [])

            profile_map = {
                AnswerProfile.FRESHER: fresher_text,
                AnswerProfile.EXPERIENCED: exp_text,
                AnswerProfile.TECHNICAL: exp_text if item["interview_round"] in [InterviewRound.TECHNICAL, InterviewRound.SYSTEM_DESIGN] else fresher_text,
                AnswerProfile.SIMPLE: fresher_text,
                AnswerProfile.PROFESSIONAL: exp_text,
                AnswerProfile.INTERNSHIP: fresher_text,
            }

            for prof, resp in profile_map.items():
                AnswerVersion.objects.update_or_create(
                    question=master,
                    profile=prof,
                    defaults={
                        "sample_response": resp,
                        "key_points": kw[:4],
                        "keywords": kw,
                        "why_it_works": "Simple, natural spoken English using real interview keywords—clear and easy to remember.",
                        "common_mistakes": ["Memorizing textbook definitions word-for-word", "Using dramatic words you wouldn't normally speak"],
                        "personalization_tips": "Add one short example from your own project, lab, or work experience.",
                        "speaking_guidance": guide,
                        "faster_approach": faster,
                        "follow_up_questions": follow_ups,
                        "status": ContentStatus.PUBLISHED,
                    },
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {new_q_count} new universal questions! Total Master Questions: {Question.objects.count()}, "
                f"Total QuestionMappings: {QuestionMapping.objects.count()}"
            )
        )
