"""
Master seed command for CodexPetra HR Portal.
All answers are SHORT, CRISP, TO THE POINT, IN EASY ENGLISH, with clear BULLET POINTS.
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
    help = "Seed short, crisp, bullet-pointed HR questions in simple human English."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Seeding crisp, bullet-pointed questions..."))

        cats = {c.slug: c for c in Category.objects.all()}
        roles = {r.slug: r for r in Role.objects.all()}
        comps = {c.slug: c for c in Company.objects.all()}

        # CRISP, BULLET-POINTED QUESTIONS
        crisp_questions = [
            # -------------------------------------------------------------
            # Q43: HANDLING HIGH-SEVERITY PRODUCTION OUTAGES (SEV-1)
            # -------------------------------------------------------------
            {
                "text": "How do you handle a high-severity production outage or critical bug when everyone is panicking?",
                "slug": "handling-high-severity-production-outages",
                "category": "situational-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("amazon-india"),
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "When production breaks, my rule is mitigation first, debugging second:\n"
                            "• Roll back immediately: Revert to the last stable release so customers stop seeing errors.\n"
                            "• Isolate the bug: Check logs and reproduce the issue locally, never by editing live files.\n"
                            "• Test and patch: Write unit tests to prove the fix, then deploy calmly."
                        ),
                        "situation": "Backend crashed during a live demo with the team panicking.",
                        "task": "Restore service safely without making things worse.",
                        "action": "Stopped live server edits, rolled back to the last Git tag, and fixed the bug locally.",
                        "result": "Restored site in 3 minutes; bug patched with zero downtime.",
                        "key_points": ["Roll back first, debug second", "Never edit live production files", "Reproduce locally with logs"],
                        "why_it_works": "Shows cool-headed composure and prioritizes customer uptime over panic.",
                        "common_mistakes": ["Editing code directly on the live server", "Blaming teammates"],
                        "personalization_tips": "Mention a hackathon or project where rolling back saved you time.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "I follow structured incident management:\n"
                            "• Containment: Flip feature flags or roll back to cut Time-to-Mitigate.\n"
                            "• Clear ownership: Incident Commander leads the technical fix; a Comms Lead updates stakeholders every 15 minutes.\n"
                            "• Blameless post-mortem: Analyze root causes with 5-Whys and add preventative alarms."
                        ),
                        "key_points": ["Feature flags & rollbacks for fast TTM", "Dedicated roles (Commander vs Comms)", "Blameless post-mortem"],
                        "why_it_works": "Demonstrates mature SRE practices that tech companies rely on.",
                        "common_mistakes": ["Letting 10 managers interrupt engineers during an outage"],
                        "personalization_tips": "Mention tools like PagerDuty or Datadog alerts.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "I rely on telemetry, not guesswork:\n"
                            "• Check the Four Golden Signals: Latency, Traffic, Errors, and Saturation.\n"
                            "• Terminate blocked queries: Check database locks before blind service restarts.\n"
                            "• Apply rate limiting: Throttle rogue traffic at the API gateway."
                        ),
                        "key_points": ["Four Golden Signals", "Inspect database locks first", "API gateway throttling"],
                        "why_it_works": "Shows data-driven troubleshooting instead of blind restarts.",
                        "common_mistakes": ["Restarting servers without capturing heap/thread dumps"],
                        "personalization_tips": "Mention Prometheus, Grafana, or pg_stat_activity.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "Here is my simple 3-step approach:\n"
                            "• Stay calm: Take a deep breath and do not rush.\n"
                            "• Undo the last change: Go back to the working version so users are safe.\n"
                            "• Find the mistake: Read the error log, test the fix on my laptop, and upload it safely."
                        ),
                        "key_points": ["Stay calm", "Undo changes to protect users", "Test on your computer before uploading"],
                        "why_it_works": "Clear, grounded, and shows emotional control.",
                        "common_mistakes": ["Panicking and making random changes"],
                        "personalization_tips": "Speak in a steady, confident voice.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "Outages require two parallel workstreams:\n"
                            "• Technical remediation: Engineers execute established rollback playbooks.\n"
                            "• Stakeholder alignment: Send scheduled status bulletins every 20 minutes to prevent executive panic.\n"
                            "• Governance: Conduct a formal post-incident review with tracked action items."
                        ),
                        "key_points": ["Remediation + regular status bulletins", "Prevents executive panic", "Tracked post-mortem items"],
                        "why_it_works": "Highlights executive presence and business continuity.",
                        "common_mistakes": ["Going silent during an outage"],
                        "personalization_tips": "Mention SLA compliance and status pages.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "As an intern, my priority is helping seniors without adding noise:\n"
                            "• Fetch logs quickly: Pull error stack traces from Sentry and share them in the incident channel.\n"
                            "• Keep the channel clear: Listen and avoid asking basic questions during the crisis.\n"
                            "• Write regression tests: Take ownership of writing tests post-incident so it never repeats."
                        ),
                        "key_points": ["Fetch error traces quickly", "Keep communication channels clear", "Write regression tests afterward"],
                        "why_it_works": "Shows humility, high self-awareness, and supportive teamwork.",
                        "common_mistakes": ["Trying to guess fixes without understanding the system"],
                        "personalization_tips": "Mention tools like Sentry or CloudWatch.",
                    },
                },
            },

            # -------------------------------------------------------------
            # Q44: REALIZING YOU WILL MISS A PROJECT DEADLINE
            # -------------------------------------------------------------
            {
                "text": "Tell me about a time you realized you were going to miss an important project deadline. What did you do?",
                "slug": "realizing-missing-project-deadline-mitigation",
                "category": "conflict-failure",
                "role": None,
                "company": comps.get("swiggy"),
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "I follow the 'No Surprises Rule'—never wait until deadline day:\n"
                            "• Flag it early: When payment webhook verification failed 3 days before our deadline, I alerted my lead immediately.\n"
                            "• Give choices: I proposed delivering the catalog and Cash-on-Delivery on Friday, and adding online payments on Monday.\n"
                            "• Result: The mentor loved the early notice and approved the plan with zero stress."
                        ),
                        "situation": "Payment webhook bug threatened final project deadline 72 hours out.",
                        "task": "Prevent an embarrassing last-minute deadline miss.",
                        "action": "Communicated 3 days early with two concrete options (de-scope or extend).",
                        "result": "Delivered core features on Friday; shipped payments on Monday with praise.",
                        "key_points": ["The No Surprises Rule", "Escalate 48-72 hours early", "Offer options: de-scope vs extension"],
                        "why_it_works": "Proves honesty and proactive communication. Recruiters love candidates who bring solutions early.",
                        "common_mistakes": ["Saying 'I never miss deadlines'", "Staying silent until the final day"],
                        "personalization_tips": "Mention a tricky third-party API or library integration issue.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "Missing a deadline is a failure of communication, not coding:\n"
                            "• Early risk visibility: I share variance data via sprint burndown charts the moment estimates slip.\n"
                            "• Trade-off matrix: I present three choices—de-scope secondary features, pair engineers on the blocker, or shift the release date.\n"
                            "• Protect quality: Never ship untested code just to hit an arbitrary date."
                        ),
                        "key_points": ["Burndown chart variance", "Scope vs Capacity vs Time choices", "Protect code quality over rushed shipping"],
                        "why_it_works": "Shows project management maturity and prevents team burnout.",
                        "common_mistakes": ["Blaming other developers or product managers"],
                        "personalization_tips": "Reference sprint velocity and Jira burndown charts.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "When facing schedule pressure, I decouple the architecture:\n"
                            "• Isolate the critical path: Separate core data ingestion from historical backfill jobs.\n"
                            "• Ship in phases: Deploy real-time APIs on time, and run batch migrations asynchronously over the weekend.\n"
                            "• Zero data loss: Maintain transactional integrity regardless of time pressure."
                        ),
                        "key_points": ["Decouple critical path from async batch jobs", "Phased deployment", "Protect transactional integrity"],
                        "why_it_works": "Solves scheduling problems through smart software architecture.",
                        "common_mistakes": ["Hacking dangerous workarounds that corrupt data"],
                        "personalization_tips": "Mention separating synchronous endpoints from async Celery/Kafka workers.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "If I know I will be late, I do three simple things:\n"
                            "• Speak up immediately: Tell my team lead two days early, not on the last hour.\n"
                            "• Explain the reason: Show the exact technical problem in plain words.\n"
                            "• Offer a plan: Suggest delivering the main working parts first, and the rest next morning."
                        ),
                        "key_points": ["Tell lead 2 days early", "Explain simply", "Deliver core parts first"],
                        "why_it_works": "Honest, reliable, and shows high integrity.",
                        "common_mistakes": ["Making excuses like 'my internet was down'"],
                        "personalization_tips": "Speak clearly and sincerely.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "I manage schedule risks through formal governance:\n"
                            "• Variance notification: Alert executive sponsors the moment critical path variance is detected.\n"
                            "• Impact analysis: Submit a revised timeline alongside a mitigation plan.\n"
                            "• Phased rollout: Secure stakeholder alignment on phased feature delivery."
                        ),
                        "key_points": ["Zero Surprises principle", "Formal impact analysis", "Phased scope delivery"],
                        "why_it_works": "Exemplifies corporate governance and executive accountability.",
                        "common_mistakes": ["Sounding defensive"],
                        "personalization_tips": "Mention risk registers and sprint milestone reports.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "As an intern, I learned to raise blockers early:\n"
                            "• Raise hand in standup: 'I am stuck on this validation hook and may fall behind.'\n"
                            "• Ask for 15 minutes of pairing: A senior showed me the pattern in 10 minutes.\n"
                            "• Lesson learned: Asking for help early protects the team's release date."
                        ),
                        "key_points": ["Raise blockers in morning standup", "Ask for 15 minutes of guidance", "Protects team release date"],
                        "why_it_works": "Shows coachability. Senior engineers love interns who don't hide when stuck.",
                        "common_mistakes": ["Sitting silently for three days while falling behind"],
                        "personalization_tips": "Share a real standup experience where pairing helped you unblock.",
                    },
                },
            },

            # -------------------------------------------------------------
            # Q45: EXPLAINING SHORT TENURE / LEAVING AFTER 1 YEAR
            # -------------------------------------------------------------
            {
                "text": "Why are you looking to leave your current company after just one year?",
                "slug": "explaining-short-tenure-leaving-after-one-year",
                "category": "personal-background",
                "role": None,
                "company": None,
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "I value stability, but I am seeking deeper engineering challenges:\n"
                            "• Gratitude: I am thankful for the foundation I built in Git, teamwork, and code reviews in my first year.\n"
                            "• Technical plateau: My project shifted into repetitive maintenance with no new development.\n"
                            "• Why CodexPetra: I want to build scalable features from scratch on modern stacks and stay for the long term."
                        ),
                        "key_points": ["Grateful for initial foundation", "Project shifted to repetitive maintenance", "Seeking long-term growth on modern tech stacks"],
                        "why_it_works": "Never badmouths the employer. Frames the transition as a pursuit of technical growth.",
                        "common_mistakes": ["Complaining about low pay or difficult managers", "Sounding like a serial job-hopper"],
                        "personalization_tips": "Mention specific technologies (React, Django, PostgreSQL) you want to build with.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "Leaving after a year was a deliberate decision based on engineering alignment:\n"
                            "• Delivered impact: I reduced query latency by 40% and containerized our build pipeline in my 12 months.\n"
                            "• Strategic pivot: The company recently shifted from product development to legacy third-party vendor support.\n"
                            "• Long-term goal: I am seeking a 3-5 year tenure building high-concurrency systems at scale."
                        ),
                        "key_points": ["Highlights delivered results first", "Objective catalyst: company pivot to vendor support", "Explicit 3-5 year commitment to the new role"],
                        "why_it_works": "Shows you left after delivering measurable results, not because of poor performance.",
                        "common_mistakes": ["Voicing personal grievances or conflicts"],
                        "personalization_tips": "State your key metric (e.g., latency cut, pipeline automated) from the past year.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "My decision is driven by technical craftsmanship:\n"
                            "• Completed milestone: Delivered automated CI/CD and reduced build times from 3 hours to 15 minutes.\n"
                            "• Architecture limitation: The stack became locked into proprietary drag-and-drop tools with zero open-source depth.\n"
                            "• Target challenge: I want to work with distributed microservices, event streaming, and database scaling."
                        ),
                        "key_points": ["Completed engineering milestones", "Proprietary tool lock-in vs open-source depth", "Desire for distributed systems scale"],
                        "why_it_works": "Appeals directly to engineering hiring managers who value technical curiosity.",
                        "common_mistakes": ["Dismissing maintenance as 'worthless work'"],
                        "personalization_tips": "Mention technologies like Kafka, Redis, or Docker.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "Here is why I want to make this move:\n"
                            "• I learned a lot: My current company taught me how real software teams work, and I am very grateful.\n"
                            "• I want to code more: Right now, my work is mostly minor text edits and small bug fixes.\n"
                            "• I want to grow here: I am looking for a company where I can write new code, work hard, and stay for years."
                        ),
                        "key_points": ["Grateful for learning", "Current work lacks coding opportunities", "Looking for multi-year stability"],
                        "why_it_works": "Sincere, humble, and completely understandable.",
                        "common_mistakes": ["Sounding angry or bitter about the current job"],
                        "personalization_tips": "Speak with genuine enthusiasm.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "My decision is guided by mutual value creation:\n"
                            "• Successfully fulfilled initial annual commitments.\n"
                            "• Reorganization shifted our department toward operational support rather than strategic engineering.\n"
                            "• Seeking a long-term partnership where my skills generate higher business impact."
                        ),
                        "key_points": ["Fulfilled annual commitments", "Department reorganization", "Long-term partnership focus"],
                        "why_it_works": "Shows corporate diplomacy and professional maturity.",
                        "common_mistakes": ["Sounding evasive"],
                        "personalization_tips": "Keep your delivery calm and measured.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "After completing one year as a trainee, I am ready for real ownership:\n"
                            "• Solid training: I learned code standards, documentation, and Git workflows.\n"
                            "• Ready for production: I want to work on live databases and user-facing APIs.\n"
                            "• Ready to contribute: I want to join CodexPetra and build tools that help thousands of people."
                        ),
                        "key_points": ["Completed trainee period successfully", "Ready for production code and ownership", "Excited about CodexPetra's mission"],
                        "why_it_works": "Shows eagerness, maturity, and readiness for a full-time role.",
                        "common_mistakes": ["Complaining about trainee tasks"],
                        "personalization_tips": "Mention your favorite project built during training.",
                    },
                },
            },

            # -------------------------------------------------------------
            # Q46: DISCOVERING A PEER VIOLATING SECURITY POLICIES
            # -------------------------------------------------------------
            {
                "text": "What would you do if you noticed a colleague emailing company client data to their personal email or sharing production credentials on WhatsApp?",
                "slug": "peer-violating-security-policies-credentials",
                "category": "situational-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("tcs"),
                "is_star_method": True,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "Client data security and NDAs are non-negotiable legal duties:\n"
                            "• Stop the action: Tell the peer immediately: 'This violates our security policy and puts client data at risk.'\n"
                            "• Report to rotate: Inform the security officer or manager immediately so passwords and tokens are rotated right away.\n"
                            "• Integrity first: Protecting company trust and client data always comes before personal friendship."
                        ),
                        "situation": "Noticed a peer sharing production credentials on an unencrypted chat app.",
                        "task": "Protect company infrastructure and client privacy from potential data breaches.",
                        "action": "Warned the peer immediately; notified the security team to rotate credentials.",
                        "result": "Credentials rotated in 15 minutes; prevented unauthorized access and preserved compliance.",
                        "key_points": ["Security & NDAs are non-negotiable", "Warn colleague and report promptly", "Rotate credentials immediately"],
                        "why_it_works": "IT companies have zero tolerance for security breaches. Demonstrates unshakeable integrity.",
                        "common_mistakes": ["Saying 'I will mind my own business'", "Covering up for a friend"],
                        "personalization_tips": "Mention awareness of ISO 27001 or client NDA agreements.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "Credential exposure is a critical incident under SOC2 and ISO-27001 compliance:\n"
                            "• Immediate containment: Alert SecOps to invalidate and rotate exposed keys across all environments.\n"
                            "• Audit trail: Inspect CloudTrail and VPC logs to check for unauthorized IP access.\n"
                            "• Systemic guardrails: Enforce HashiCorp Vault with short-lived tokens and Data Loss Prevention (DLP) so humans cannot leak secrets."
                        ),
                        "key_points": ["SOC2/ISO compliance", "Immediate credential revocation", "Architectural guardrails (Vault/DLP)"],
                        "why_it_works": "Combines ethical responsibility with technical system design that prevents leaks permanently.",
                        "common_mistakes": ["Treating leaks as casual office drama"],
                        "personalization_tips": "Mention AWS Secrets Manager or Vault.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "Any credential shared on an unencrypted channel must be treated as fully compromised:\n"
                            "• Automated rotation: Trigger secret rotation pipelines via AWS KMS or CI/CD immediately.\n"
                            "• Audit inspection: Review access logs to verify no unauthorized sessions were initiated.\n"
                            "• Zero-Trust transition: Switch from static passwords to IAM roles with 1-hour ephemeral STS tokens."
                        ),
                        "key_points": ["Treat leaked credentials as 100% compromised", "Audit access logs", "Adopt ephemeral STS tokens"],
                        "why_it_works": "Demonstrates cloud security engineering expertise.",
                        "common_mistakes": ["Waiting until tomorrow to change passwords"],
                        "personalization_tips": "Mention AWS STS, IAM roles, or SSH key pairs.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "Security is something you can never ignore:\n"
                            "• Tell them to stop: Remind the colleague that sharing passwords outside is against company rules.\n"
                            "• Inform the team lead: Tell the lead right away so they can change the password.\n"
                            "• Protect customers: If hackers get that password, clients could lose money, so doing the right thing comes first."
                        ),
                        "key_points": ["Never ignore security breaches", "Tell colleague and inform lead immediately", "Protect company and customers"],
                        "why_it_works": "Direct, honest, and grounded in common sense.",
                        "common_mistakes": ["Being afraid to report wrongdoing"],
                        "personalization_tips": "Deliver with firm conviction.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "Client confidentiality and information security are paramount institutional responsibilities:\n"
                            "• Factual escalation: Report the event through designated compliance channels without personal bias.\n"
                            "• Risk mitigation: Ensure immediate secret revocation to limit organizational exposure.\n"
                            "• Governance: Support the compliance review to reinforce departmental security protocols."
                        ),
                        "key_points": ["Factual compliance escalation", "Immediate secret revocation", "Reinforce governance protocols"],
                        "why_it_works": "Shows executive professionalism and alignment with corporate governance.",
                        "common_mistakes": ["Gossiping with coworkers"],
                        "personalization_tips": "Maintain a calm, objective tone.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "As an intern, I know security is the #1 rule in software:\n"
                            "• Warn the peer: 'Stop, this violates our agreement and can get us terminated.'\n"
                            "• Tell my mentor: Inform my mentor immediately so the team can change the password.\n"
                            "• Client trust: Client trust takes years to build and seconds to lose—protecting it is everyone's job."
                        ),
                        "key_points": ["Security is the #1 rule", "Warn peer and tell mentor immediately", "Protect client trust"],
                        "why_it_works": "Shows maturity and respect for workplace rules.",
                        "common_mistakes": ["Thinking 'I'm only an intern so it's not my problem'"],
                        "personalization_tips": "Mention your college orientation training on data confidentiality.",
                    },
                },
            },

            # -------------------------------------------------------------
            # PUZZLE 5: TWO BURNING ROPES TO MEASURE 45 MINUTES
            # -------------------------------------------------------------
            {
                "text": "Puzzle: You have two non-uniform ropes. Each rope takes exactly 60 minutes to burn from end to end, but they burn at uneven rates. Using only these two ropes and a lighter, how can you measure an exact duration of 45 minutes?",
                "slug": "puzzle-two-burning-ropes-45-minutes",
                "category": "puzzles-analytical-riddles",
                "role": None,
                "company": comps.get("infosys"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "The trick is: lighting a rope from BOTH ends cuts its burn time in half to exactly 30 minutes!\n"
                            "• Step 1 (Time = 0): Light Rope 1 from BOTH ends, and Rope 2 from ONE end only.\n"
                            "• Step 2 (Time = 30m): Rope 1 burns out completely (30 mins passed). Rope 2 now has exactly 30 mins left.\n"
                            "• Step 3: Immediately light the OTHER end of Rope 2!\n"
                            "• Step 4: Because Rope 2 is now burning from both ends, its remaining 30 mins will burn in 15 mins.\n"
                            "• Total elapsed time: 30 + 15 = 45 minutes!"
                        ),
                        "key_points": ["Lighting both ends halves burn time to 30 mins", "Light Rope 1 (both ends) and Rope 2 (one end) at T=0", "Light other end of Rope 2 at T=30", "Total time: 30 + 15 = 45 minutes"],
                        "why_it_works": "Explaining the 30 + 15 sequence clearly and confidently proves analytical problem solving.",
                        "common_mistakes": ["Trying to cut the rope in half (fails because ropes burn unevenly)", "Forgetting to light Rope 2 at the start"],
                        "personalization_tips": "Use hand gestures to illustrate lighting both ends.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "We use dual-end ignition as a mathematical halving operator:\n"
                            "• Spatial length is invalid due to non-uniform burn density.\n"
                            "• Dual-end flame fronts meet at the 30-minute mark regardless of rate variance.\n"
                            "• Burn Rope 1 (dual) + Rope 2 (single) -> At T=30, Rope 1 exhausts, leaving 30m in Rope 2.\n"
                            "• Apply dual-end ignition to Rope 2 -> Exhausts in 15m. Total interval = 45 minutes."
                        ),
                        "key_points": ["Dual-end ignition as a halving operator", "Spatial length is non-uniform", "30 + 15 = 45 minutes exact"],
                        "why_it_works": "Shows mathematical rigor and theoretical formulation.",
                        "common_mistakes": ["Assuming uniform burn rate"],
                        "personalization_tips": "Relate to invariant transformations in algorithms.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "Modeled as a discrete state machine with two capacity timers:\n"
                            "• State 0 (T=0): Rope 1 rate = 2 (both ends), Rope 2 rate = 1 (one end).\n"
                            "• Event 1 (T=30): Rope 1 reaches 0. Rope 2 remaining capacity = 30. Transition Rope 2 to rate = 2.\n"
                            "• Event 2 (T=45): Rope 2 reaches 0 (30 / 2 = 15m). Total elapsed time = 45 minutes."
                        ),
                        "key_points": ["State machine capacity model", "Consumption rates (Rate 1 vs Rate 2)", "Deterministic sum = 45m"],
                        "why_it_works": "Appeals to computer science interviewers through state machine thinking.",
                        "common_mistakes": ["Confusing burning rate with length"],
                        "personalization_tips": "Mention finite state machines (FSM).",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "Here is the simple 3-step solution:\n"
                            "• Light Rope 1 from BOTH ends and Rope 2 from ONE end.\n"
                            "• When Rope 1 burns up completely, exactly 30 minutes have passed.\n"
                            "• At that moment, light the other end of Rope 2. Its remaining 30 minutes will burn out in 15 minutes.\n"
                            "• When Rope 2 is gone, exactly 30 + 15 = 45 minutes have passed!"
                        ),
                        "key_points": ["Both ends of Rope 1 + one end of Rope 2", "Rope 1 finishes in 30 mins", "Light other end of Rope 2 for 15 mins", "Total: 45 minutes"],
                        "why_it_works": "Easy to follow, crisp, and 100% accurate.",
                        "common_mistakes": ["Overcomplicating the explanation"],
                        "personalization_tips": "Deliver with an easy, friendly tone.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "The solution decouples temporal measurement from physical variance:\n"
                            "• Concurrent baseline: Dual ignition of Asset 1 creates a precise 30-minute interval.\n"
                            "• Secondary calibration: Activating dual ignition on Asset 2 at T=30 halves its remaining 30-minute capacity.\n"
                            "• Outcome: Guaranteed 45-minute elapsed duration."
                        ),
                        "key_points": ["Decouples temporal measurement from spatial variance", "Concurrent dual-ignition calibration", "Guaranteed 45-minute benchmark"],
                        "why_it_works": "Structured, precise, and executive.",
                        "common_mistakes": ["Using jargon without clear steps"],
                        "personalization_tips": "Keep the cadence steady and crisp.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "This was one of my favorite campus puzzles:\n"
                            "• The key trick: Lighting both ends burns the rope in 30 minutes, no matter how uneven it is.\n"
                            "• The sequence: Light both ends of Rope 1 and one end of Rope 2. When Rope 1 finishes, light Rope 2's other end.\n"
                            "• Total time: 30 minutes + 15 minutes = 45 minutes exactly!"
                        ),
                        "key_points": ["Lighting both ends halves the time", "Sequence: 30m + 15m", "Simple math check = 45 minutes"],
                        "why_it_works": "Enthusiastic, clear, and demonstrates fast learning.",
                        "common_mistakes": ["Trying to fold the rope in half"],
                        "personalization_tips": "Share your excitement about learning logic puzzles.",
                    },
                },
            },

            # -------------------------------------------------------------
            # CRITICAL TECH 5: PROCESSES VS THREADS & CONTEXT SWITCHING
            # -------------------------------------------------------------
            {
                "text": "How do you explain the difference between a Process and a Thread, and what a Context Switch is, using simple everyday analogies?",
                "slug": "processes-threads-context-switching-analogies",
                "category": "critical-engineering-judgment",
                "role": roles.get("sde-backend"),
                "company": comps.get("zoho"),
                "is_star_method": False,
                "is_featured": True,
                "answers": {
                    AnswerProfile.FRESHER: {
                        "sample_response": (
                            "I use the 'Apartments and Roommates' analogy:\n"
                            "• Process (Separate Apartments): Has its own private kitchen, lock, and electricity bill (isolated memory). If Apartment 1 catches fire, Apartment 2 is completely safe.\n"
                            "• Thread (Roommates in the Same Apartment): They share the same fridge and living room (shared memory). Talking is super fast, but if one roommate leaves the stove on, the whole apartment crashes! That is why threads need locks (mutexes).\n"
                            "• Context Switch (Packing and Unpacking Tools): Imagine one desk shared by two workers. When Worker 1 stops, they must pack all their tools into a box, and Worker 2 must unpack their tools before working. That packing time is the CPU context switch—necessary overhead where no real work gets done."
                        ),
                        "key_points": ["Process: Separate apartments with isolated memory", "Thread: Roommates sharing the same apartment (fast, but need locks)", "Context switch: Packing/unpacking tools on a shared desk"],
                        "why_it_works": "Unforgettable, simple, and technically accurate.",
                        "common_mistakes": ["Confusing processes with threads", "Forgetting why thread mutexes are needed"],
                        "personalization_tips": "Mention viewing processes and threads in Windows Task Manager.",
                    },
                    AnswerProfile.EXPERIENCED: {
                        "sample_response": (
                            "At an OS level, they represent resource allocation vs scheduling:\n"
                            "• Process: Owns virtual memory address space, Page Tables, and file descriptors. High isolation, but IPC incurs kernel overhead.\n"
                            "• Thread: Owns Program Counter, registers, and stack, but shares heap memory. Ultra-fast, but requires mutexes to prevent race conditions.\n"
                            "• Context Switch: OS saves CPU registers and flushes the TLB/cache. TLB invalidation and L1/L2 cache misses are the true latency killers in high-scale backends."
                        ),
                        "key_points": ["Process = unit of resource allocation", "Thread = unit of CPU execution", "Context switch cost: TLB invalidation and cache thrashing"],
                        "why_it_works": "Demonstrates operating systems depth and production performance awareness.",
                        "common_mistakes": ["Thinking context switches only cost CPU cycles"],
                        "personalization_tips": "Mention profiling with Linux perf or pidstat.",
                    },
                    AnswerProfile.TECHNICAL: {
                        "sample_response": (
                            "Under Linux, both use the clone() syscall:\n"
                            "• Threads use CLONE_VM | CLONE_FILES flags to share memory and descriptors.\n"
                            "• Processes do not share memory, utilizing Copy-On-Write (COW) pages.\n"
                            "• Context Switch: Thread switches only swap registers and stack pointers. Process switches reload CR3 register, which flushes the Translation Lookaside Buffer (TLB), triggering expensive page-table walks."
                        ),
                        "key_points": ["Linux clone() syscall with CLONE_VM", "Copy-On-Write (COW) memory", "CR3 register reload and TLB cache flush"],
                        "why_it_works": "Deep kernel-level architecture mastery.",
                        "common_mistakes": ["Confusing user-space threads with kernel threads"],
                        "personalization_tips": "Mention clone() and COW memory in C/Linux.",
                    },
                    AnswerProfile.SIMPLE: {
                        "sample_response": (
                            "Here is the easiest way to understand them:\n"
                            "• Process: Two separate houses. House A cannot see inside House B. If House A has a power cut, House B is fine.\n"
                            "• Thread: Two workers in the same office. They share the same coffee machine, so they can talk instantly. But if one spills water on the main computer, both get interrupted.\n"
                            "• Context Switch: A teacher having only one blackboard. Every time a new student comes up, the teacher must erase the whole board and write new notes. Erasing takes time, and no learning happens during that time."
                        ),
                        "key_points": ["Separate houses for Process", "Workers in same office for Thread", "Erasing the blackboard for Context Switch"],
                        "why_it_works": "Zero technical jargon, crystal clear, and completely memorable.",
                        "common_mistakes": ["Using complex words like 'registers' in a simple English response"],
                        "personalization_tips": "Speak with a friendly, relaxed tone.",
                    },
                    AnswerProfile.PROFESSIONAL: {
                        "sample_response": (
                            "Concurrency architecture balances isolation versus throughput:\n"
                            "• Processes guarantee security and fault isolation across service boundaries.\n"
                            "• Threads optimize computational throughput against shared memory within service instances.\n"
                            "• Context switching represents operational overhead, managed via asynchronous I/O and tuned thread pools to prevent CPU cycle waste."
                        ),
                        "key_points": ["Isolation vs throughput balance", "Fault isolation across boundaries", "Thread pool tuning to minimize context switch overhead"],
                        "why_it_works": "Connects foundational computer science with enterprise performance governance.",
                        "common_mistakes": ["Treating concurrency as purely academic"],
                        "personalization_tips": "Mention thread pool sizing in production servers.",
                    },
                    AnswerProfile.INTERNSHIP: {
                        "sample_response": (
                            "I use the kitchen analogy our lab professor taught us:\n"
                            "• Process: A private restaurant kitchen with its own ingredients.\n"
                            "• Thread: Multiple chefs in the same kitchen sharing the stove and knives. They cook faster, but must be careful not to bump into each other.\n"
                            "• Context Switch: Stopping Chef 1, packing their spices, and bringing Chef 2 to the stove. Creating 1,000 threads slows your computer down because the CPU spends all its time packing and unpacking instead of cooking!"
                        ),
                        "key_points": ["Kitchen and chefs analogy", "Shared knives and stove (need for synchronization)", "Why too many threads slow the system down (thread thrashing)"],
                        "why_it_works": "Shows conceptual clarity and explains why thread thrashing happens in real code.",
                        "common_mistakes": ["Thinking more threads always makes code faster"],
                        "personalization_tips": "Mention your first multithreading lab experiment.",
                    },
                },
            },
        ]

        total_questions = 0
        total_answers = 0

        for q_data in crisp_questions:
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
                f"Successfully seeded {total_questions} crisp, bullet-pointed questions with {total_answers} answers!"
            )
        )
