"""Seed 45+ CS, Frontend, Full Stack, Cloud, DevOps & Cybersecurity questions."""
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.content.models import DifficultyLevel, InterviewRound, Question
from apps.content.dept_seeder import seed_department_batch

TECH_COS = ["google", "microsoft", "amazon", "meta", "atlassian", "uber", "flipkart", "swiggy", "razorpay", "tcs", "infosys", "wipro", "zoho", "freshworks"]
SEC_COS = ["cisco", "stripe", "paypal", "visa", "razorpay", "jpmorgan-chase", "microsoft", "google"]

ITEMS = [
    # Frontend & Full Stack
    ("How does the React Virtual DOM work and why is it fast?", "technical-problem-solving", "Frontend & React", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["in-memory tree", "diffing", "minimal DOM updates"],
     "• Idea: React keeps a lightweight copy of the UI in memory (Virtual DOM).\n• Update: When state changes, it compares the new tree with the old one (diffing) and updates only the changed parts in the real browser DOM.",
     "• Performance: Direct DOM writes are slow; batching minimal diffs keeps UI smooth. Keys help React match list items accurately.",
     TECH_COS, ["frontend-developer", "full-stack-engineer", "sde-backend"]),

    ("What is the difference between useEffect and useMemo in React?", "technical-problem-solving", "Frontend & React", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["side effects", "cached value", "render cycle"],
     "• useEffect: Runs side effects AFTER render (like fetching API data or setting timers).\n• useMemo: Caches an expensive calculation DURING render so it only re-runs when dependencies change.",
     "• Rule: Never use useEffect just to compute derived state—use useMemo or plain variables instead.",
     TECH_COS, ["frontend-developer", "full-stack-engineer"]),

    ("What is the difference between CSS Flexbox and CSS Grid?", "technical-problem-solving", "Frontend & CSS", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["1D row/column", "2D rows and columns", "layout"],
     "• Flexbox: 1-dimensional—great for aligning items in a single row OR column (like navbars and button groups).\n• Grid: 2-dimensional—controls rows AND columns together (like full page layouts and card grids).",
     "• Practice: Often used together—Grid for the outer page skeleton, Flexbox inside each card.",
     TECH_COS, ["frontend-developer", "full-stack-engineer"]),

    ("Explain Debouncing vs Throttling with a real UI example.", "technical-problem-solving", "Frontend Performance", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["search input", "scroll/resize", "reduce API calls"],
     "• Debounce: Waits until the user STOPS typing for X ms before firing (ideal for search bars).\n• Throttle: Fires at most once every X ms while an action keeps happening (ideal for scroll or window resize).",
     "• Impact: Both protect your backend APIs from flooding and keep the browser responsive.",
     TECH_COS, ["frontend-developer", "full-stack-engineer", "sde-backend"]),

    ("Compare localStorage, sessionStorage, and Cookies.", "technical-problem-solving", "Web Security & Storage", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["persistence", "tab scope", "sent with HTTP", "HttpOnly"],
     "• localStorage: Stays saved even after closing the browser (~5 MB, never sent to server automatically).\n• sessionStorage: Cleared when the tab closes.\n• Cookies: Tiny (~4 KB), sent automatically with every HTTP request—use HttpOnly + Secure flags for auth tokens.",
     "• Security: Never store sensitive auth tokens in localStorage if XSS is a risk—prefer HttpOnly cookies.",
     TECH_COS + SEC_COS, ["frontend-developer", "full-stack-engineer", "cybersecurity-engineer"]),

    ("What is CORS and why do browsers enforce it?", "technical-problem-solving", "Web & APIs", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["Same-Origin Policy", "Access-Control-Allow-Origin", "preflight OPTIONS"],
     "• Purpose: CORS stops random malicious websites from reading your API responses using a logged-in user's browser.\n• Fix: The backend server explicitly lists allowed frontend origins in the Access-Control-Allow-Origin header.",
     "• Note: CORS is enforced by browsers, not curl/Postman, and browsers send an OPTIONS preflight for non-simple requests.",
     TECH_COS, ["frontend-developer", "full-stack-engineer", "sde-backend", "cybersecurity-engineer"]),

    ("What is SSR (Server-Side Rendering) vs CSR (Client-Side Rendering)?", "technical-problem-solving", "Web Architecture", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["SEO", "first paint", "HTML from server", "SPA"],
     "• CSR (React SPA): Browser downloads an empty HTML + JS bundle and builds the UI locally—great for dashboards, weaker for SEO.\n• SSR (Next.js): Server builds full HTML per request—faster first paint and great for Google SEO.",
     "• Hybrid: Pre-render static public pages (SSG) for SEO while keeping interactive user tools client-side.",
     TECH_COS, ["frontend-developer", "full-stack-engineer"]),

    ("Why do teams use TypeScript instead of plain JavaScript?", "technical-problem-solving", "Frontend & Full Stack", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["static types", "catch bugs at compile time", "IDE autocomplete"],
     "• Benefit: TypeScript catches typos, missing fields, and null bugs while you code—before users ever hit them.\n• Team Scale: Makes refactoring large codebases much safer with clear API interfaces.",
     "• Trade-off: Slight setup overhead upfront, huge time savings in maintenance.",
     TECH_COS, ["frontend-developer", "full-stack-engineer"]),

    ("What is Web Accessibility (a11y) and name 3 quick wins?", "technical-problem-solving", "Frontend Engineering", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["semantic HTML", "alt text", "keyboard focus", "ARIA"],
     "• Goal: Make websites usable by everyone, including screen-reader and keyboard-only users.\n• 3 Quick Wins: Use real <button> and <nav> tags, add alt text to images, and keep clear keyboard focus outlines & color contrast.",
     "• Value: Improves SEO and usability for all users, not just assistive tech.",
     ["google", "microsoft", "apple", "adobe", "atlassian"], ["frontend-developer", "full-stack-engineer"]),

    ("What is the JavaScript Event Loop in simple terms?", "technical-problem-solving", "JavaScript Internals", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["call stack", "microtask queue", "macrotask", "non-blocking"],
     "• Idea: JS runs on a single main thread. Sync code runs on the Call Stack, while async callbacks wait in queues.\n• Order: When the stack empties, the Event Loop runs all Microtasks (Promises) first, then Macrotasks (setTimeout).",
     "• Tip: Never run heavy synchronous loops on the main thread or the entire UI freezes.",
     TECH_COS, ["frontend-developer", "full-stack-engineer"]),

    # Full Stack & Backend Architecture
    ("What is the N+1 Query Problem and how do you fix it?", "technical-problem-solving", "DBMS & Backend", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["ORM loop", "select_related", "prefetch_related", "JOIN"],
     "• Problem: Fetching 50 orders in 1 query, then running 50 separate queries in a loop to fetch each customer = 51 queries!\n• Fix: Eager-load related records in 1–2 queries using SQL JOINs (or select_related / prefetch_related in Django).",
     "• Impact: One of the fastest ways to speed up slow API endpoints.",
     TECH_COS, ["sde-backend", "full-stack-engineer"]),

    ("What is Offset Pagination vs Cursor Pagination?", "technical-problem-solving", "Backend & APIs", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["OFFSET slow on big tables", "cursor/ID bookmark", "no skipped rows"],
     "• Offset (?page=5): Simple, but gets slow on deep pages and skips/duplicates rows if new items are inserted.\n• Cursor (?after_id=100): Uses an indexed ID/timestamp bookmark—stays fast at any depth and works smoothly for infinite feeds.",
     "• Choice: Offset for admin tables with page numbers; Cursor for social feeds and logs.",
     ["meta", "uber", "swiggy", "flipkart", "amazon"], ["sde-backend", "full-stack-engineer"]),

    ("What is Idempotency in Payment APIs and why is it critical?", "technical-problem-solving", "Backend & Fintech", InterviewRound.SYSTEM_DESIGN, DifficultyLevel.MEDIUM,
     ["double charge", "idempotency key", "safe retry"],
     "• Problem: If a user clicks 'Pay' and the network drops, retrying the request could charge their card twice.\n• Fix: Client sends a unique Idempotency-Key; the server saves the first result and returns that exact same response on retries without charging again.",
     "• Fintech Must-Have: Standard across Stripe, Razorpay, and PhonePe.",
     ["stripe", "razorpay", "phonepe", "paypal", "visa", "jpmorgan-chase"], ["sde-backend", "full-stack-engineer"]),

    ("Compare JWT vs Server-Side Session Authentication.", "technical-problem-solving", "Backend & Security", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["stateless token", "session store", "revocation", "short expiry"],
     "• Sessions: Server stores session ID in Redis/DB—easy to log someone out instantly.\n• JWT: Self-contained signed token—no DB lookup needed per request, but harder to revoke early until it expires.\n• Best Practice: Keep JWTs short-lived (15 min) with revocable refresh tokens.",
     "• Security: Always verify the JWT signature and alg header on the server.",
     TECH_COS + SEC_COS, ["sde-backend", "full-stack-engineer", "cybersecurity-engineer"]),

    ("What is Monolith vs Microservices, and when should a team start with a Monolith?", "technical-problem-solving", "System Design", InterviewRound.SYSTEM_DESIGN, DifficultyLevel.MEDIUM,
     ["modular monolith", "network latency", "independent scaling", "team size"],
     "• Monolith: One deployable codebase—fast to build, easy to debug, zero network overhead.\n• Microservices: Separate services per domain—great for large teams and independent scaling, but adds network, tracing, and deployment complexity.\n• Rule: Start with a clean modular monolith and split only when team or scale bottlenecks demand it.",
     "• Wisdom: Microservices solve organizational scaling, not small-startup speed.",
     TECH_COS, ["sde-backend", "full-stack-engineer", "cloud-engineer"]),

    ("What is the CAP Theorem in Distributed Systems?", "technical-problem-solving", "System Design", InterviewRound.SYSTEM_DESIGN, DifficultyLevel.HARD,
     ["Consistency", "Availability", "Partition Tolerance"],
     "• Rule: During a network split (Partition), a distributed database must choose between Consistency (every node returns the latest write) or Availability (every node responds even if slightly stale).\n• Examples: Banking picks CP (accuracy first); social feeds pick AP (stay online).",
     "• Note: Network partitions always happen in real life, so the real choice is CP vs AP.",
     ["google", "amazon", "uber", "databricks", "snowflake"], ["sde-backend", "cloud-engineer"]),

    ("What is Rate Limiting and how does Token Bucket work?", "technical-problem-solving", "System Design", InterviewRound.SYSTEM_DESIGN, DifficultyLevel.MEDIUM,
     ["prevent abuse", "429 Too Many Requests", "Redis", "burst allowance"],
     "• Purpose: Caps how many requests a user/IP can make per minute to stop bots and protect servers.\n• Token Bucket: A bucket refills tokens at a steady rate up to a max capacity—allows short bursts while enforcing the average limit, returning HTTP 429 when empty.",
     "• Real Use: Implemented at API Gateway or Redis before hitting application logic.",
     TECH_COS, ["sde-backend", "cloud-engineer", "cybersecurity-engineer"]),

    ("What is WebSockets vs HTTP Long Polling?", "technical-problem-solving", "Web & Real-Time", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["full-duplex", "persistent connection", "chat/live prices"],
     "• Polling: Client keeps asking the server 'any updates?' repeatedly—wastes headers and connections.\n• WebSockets: Opens one persistent two-way connection so server and client can push messages instantly—ideal for chat, live scores, and stock tickers.",
     "• Alternative: Use Server-Sent Events (SSE) if only server-to-client streaming is needed.",
     ["uber", "swiggy", "zerodha", "meta", "google"], ["sde-backend", "frontend-developer", "full-stack-engineer"]),

    ("What is Database Connection Pooling and why does it matter?", "technical-problem-solving", "DBMS & Performance", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["reuse TCP connections", "avoid handshake cost", "max connections"],
     "• Problem: Opening a new database TCP + auth connection on every API call takes tens of milliseconds and overwhelms the DB.\n• Solution: A connection pool keeps a small set of open DB connections ready and reuses them across requests.",
     "• Production Tip: Tune pool size carefully—too many idle connections can exhaust DB RAM.",
     ["oracle", "amazon", "flipkart", "razorpay"], ["sde-backend", "cloud-devops"]),

    ("What is GraphQL and how does it compare to REST?", "technical-problem-solving", "Web & APIs", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["exact fields", "over-fetching", "single endpoint", "HTTP caching"],
     "• REST: Multiple resource URLs returning fixed JSON shapes—simple and leverages HTTP caching well.\n• GraphQL: Single endpoint where the client asks for the exact fields it needs—stops over-fetching on mobile, though caching and N+1 queries need extra care.",
     "• Choice: REST for public/simple APIs; GraphQL for complex UI screens pulling from many entities.",
     ["meta", "shopify", "atlassian", "netflix", "amazon"], ["frontend-developer", "full-stack-engineer", "sde-backend"]),

    # Cloud & DevOps
    ("What is a VPC, Public Subnet, and Private Subnet in Cloud?", "technical-problem-solving", "Cloud Architecture", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["isolated network", "Internet Gateway", "NAT", "DB in private subnet"],
     "• VPC: Your own private virtual network in the cloud.\n• Public vs Private: Public subnets have a route to the Internet Gateway (for Load Balancers); Private subnets have no direct inbound internet access (for databases and backend workers).",
     "• Security Rule: Never put production databases in a public subnet.",
     ["amazon", "microsoft", "google", "ibm", "accenture"], ["cloud-engineer", "cloud-devops", "cybersecurity-engineer"]),

    ("Compare Object Storage (S3), Block Storage (EBS), and File Storage (EFS).", "technical-problem-solving", "Cloud Storage", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["images/backups", "VM disk", "shared NFS"],
     "• Object (S3): Unlimited storage accessed via HTTP for images, videos, backups, and static sites.\n• Block (EBS): Fast virtual hard drive attached to one EC2 server for OS and databases.\n• File (EFS): Shared network folder mounted by multiple servers at once.",
     "• Cost Tip: Move cold S3 logs to Glacier/Archive tiers automatically with lifecycle rules.",
     ["amazon", "microsoft", "google", "snowflake", "databricks"], ["cloud-engineer", "cloud-devops"]),

    ("What is Blue-Green Deployment vs Canary Deployment?", "technical-problem-solving", "DevOps & Release", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["zero downtime", "instant rollback", "gradual traffic shift"],
     "• Blue-Green: Keep two identical environments (old Blue, new Green). Test Green, flip load balancer 100%, and flip back instantly if anything breaks.\n• Canary: Send just 5% of real traffic to the new version first, watch error metrics, then gradually roll to 100%.",
     "• Safety: Canary limits blast radius; Blue-Green gives instant full rollback.",
     ["amazon", "google", "microsoft", "atlassian", "uber"], ["cloud-devops", "cloud-engineer"]),

    ("What is Infrastructure as Code (IaC) like Terraform and why use it?", "technical-problem-solving", "DevOps & Cloud", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["version-controlled infra", "repeatable", "no manual clicking"],
     "• Idea: Write server, network, and database setups in code files (like Terraform) instead of clicking manually in the cloud console.\n• Benefits: Version-controlled in Git, peer-reviewed, repeatable across dev/staging/prod, and avoids human config drift.",
     "• Tip: Store Terraform state remotely with locking so teammates don't overwrite each other.",
     ["amazon", "microsoft", "google", "ibm", "tcs", "infosys"], ["cloud-devops", "cloud-engineer"]),

    ("What is a Reverse Proxy (like Nginx) and what jobs does it handle?", "technical-problem-solving", "Cloud & Networking", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["TLS termination", "load balancing", "static files", "hide backend IP"],
     "• Definition: A server sitting in front of your backend apps that receives client requests first.\n• Jobs: Terminates HTTPS/TLS, routes paths (/api vs /), serves static files fast, compresses responses, and hides internal backend servers.",
     "• Bonus: Also handles basic rate limiting and request buffering.",
     ["cisco", "amazon", "google", "zoho", "flipkart"], ["cloud-devops", "cloud-engineer", "sde-backend"]),

    ("What are DNS A, CNAME, and MX records?", "technical-problem-solving", "Networking & Cloud", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["domain to IP", "alias", "email routing", "TTL"],
     "• A Record: Maps a domain name directly to an IPv4 address.\n• CNAME: Points one domain name as an alias to another domain.\n• MX Record: Tells the internet which mail servers handle email for your domain.",
     "• Ops Tip: Lower DNS TTL before a server migration so cached IPs expire quickly.",
     ["cisco", "google", "amazon", "microsoft"], ["cloud-engineer", "cloud-devops", "cybersecurity-engineer"]),

    ("Explain the Principle of Least Privilege in IAM (Cloud Security).", "technical-problem-solving", "Cloud & Security", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["minimum permissions", "roles over root keys", "limit blast radius"],
     "• Rule: Give every user and service ONLY the exact permissions needed for its job—never blanket Admin access.\n• Benefit: If an API key or server is compromised, the attacker cannot touch unrelated databases or billing.",
     "• Cloud Practice: Use short-lived IAM Roles instead of hardcoded long-lived access keys.",
     SEC_COS + ["amazon", "microsoft", "google"], ["cloud-engineer", "cloud-devops", "cybersecurity-engineer"]),

    ("What are the 3 Pillars of Observability (Logs, Metrics, Traces)?", "technical-problem-solving", "DevOps & SRE", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["what happened", "numbers over time", "request journey"],
     "• Metrics: Fast numbers over time (CPU %, 5xx error rate, p99 latency) used for alerts.\n• Logs: Detailed timestamped event lines showing exact error messages.\n• Traces: Follow one single request across microservices to pinpoint which service slowed down.",
     "• Workflow: Alert fires on Metric → Trace finds the slow service → Logs show the exact exception.",
     ["google", "amazon", "uber", "databricks", "atlassian"], ["cloud-devops", "cloud-engineer", "sde-backend"]),

    # Cybersecurity
    ("What is CSRF (Cross-Site Request Forgery) and how do you prevent it?", "technical-problem-solving", "Cybersecurity", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["forged cookie request", "CSRF token", "SameSite cookie"],
     "• Attack: A malicious site tricks a logged-in user's browser into silently sending a state-changing request (like changing an email) using their saved cookies.\n• Prevention: Use SameSite=Lax/Strict cookies and verify an unpredictable anti-CSRF token on every state-changing request.",
     "• Note: GET requests should never change server state.",
     SEC_COS, ["cybersecurity-engineer", "full-stack-engineer", "sde-backend"]),

    ("What is the difference between Symmetric and Asymmetric Encryption?", "technical-problem-solving", "Cybersecurity", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["same key (AES)", "public/private key (RSA)", "TLS handshake"],
     "• Symmetric (e.g., AES): Uses the exact same secret key to lock and unlock—super fast for bulk data, but sharing the key safely is hard.\n• Asymmetric (e.g., RSA/ECC): Uses a public key to lock and a private key to unlock—slower, used for identity and key exchange.\n• Real World: HTTPS uses asymmetric crypto first to agree on a fast symmetric session key.",
     "• Summary: Asymmetric for trust/key exchange; symmetric for speed.",
     SEC_COS, ["cybersecurity-engineer", "sde-backend", "cloud-engineer"]),

    ("What is Zero Trust Security?", "technical-problem-solving", "Cybersecurity", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["never trust always verify", "micro-segmentation", "identity per request"],
     "• Old Model: Trust anyone inside the office network/VPN.\n• Zero Trust: Never trust automatically—even inside the network, verify user identity, device health, and least-privilege permissions on every single request.",
     "• Why Now: Remote work and cloud apps erased the old office perimeter.",
     ["cisco", "microsoft", "google", "ibm", "accenture"], ["cybersecurity-engineer", "cloud-engineer"]),

    ("What is a Firewall vs a WAF (Web Application Firewall)?", "technical-problem-solving", "Cybersecurity", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["Network L3/L4 ports", "HTTP L7 payloads", "block SQLi/XSS"],
     "• Network Firewall: Inspects IPs and ports (blocking port 22 or 3306 from the public internet).\n• WAF: Inspects HTTP web traffic at Layer 7 to block SQL injection, XSS, and bad bot patterns before they hit your app.",
     "• Defense: Use both together—a WAF does not replace fixing vulnerable code!",
     SEC_COS, ["cybersecurity-engineer", "cloud-engineer", "cloud-devops"]),

    ("What is SAST vs DAST in Application Security?", "technical-problem-solving", "Cybersecurity & DevSecOps", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["static code scan", "dynamic running app scan", "CI pipeline"],
     "• SAST (White-box): Scans source code before running it to catch hardcoded secrets or unsafe SQL strings in CI.\n• DAST (Black-box): Tests the running app from the outside like an attacker to spot misconfigured headers, auth flaws, and live XSS.",
     "• Best Practice: Run fast SAST on every PR and DAST on staging before release.",
     SEC_COS + ["atlassian", "ibm"], ["cybersecurity-engineer", "cloud-devops", "qa-sdet"]),
]


class Command(BaseCommand):
    help = "Seed CS, Frontend, Full Stack, Cloud, DevOps & Cybersecurity questions."

    @transaction.atomic
    def handle(self, *args, **options):
        created = seed_department_batch(ITEMS)
        self.stdout.write(
            self.style.SUCCESS(f"CS/Cloud/Security batch done: {created} new questions. Total: {Question.objects.count()}")
        )
