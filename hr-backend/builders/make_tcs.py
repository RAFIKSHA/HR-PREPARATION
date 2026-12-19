import json
import os

OUT_PATH = r"D:\codexpetra-hr\hr-backend\company_data\tcs.json"

questions = [
    {
        "id_code": "TCS-01",
        "text": "Tell me about yourself.",
        "slug": "tcs-tell-me-about-yourself",
        "category": "introductions",
        "company": "tcs",
        "is_star_method": False,
        "is_featured": True,
        "key_points": ["Name and branch", "One project or core skill", "Genuine reason for choosing TCS"],
        "why_it_works": "Follows the Present-Past-Future (PPF) formula. Covers relevant engineering background without reciting resume grades or school details.",
        "common_mistakes": ["Reading your resume line by line", "Starting with school marks and percentages", "Speaking longer than 90 seconds"],
        "personalization_tips": "Replace the project with whatever you actually built—even a simple calculator or hobby website works if you wrote the code yourself.",
        "answers": {
            "fresher": {
                "sample_response": "• Present: I'm a final-year CSE student from Chennai. I enjoy building small, practical web applications.\n• Past: My recent project was a college event portal in Java and MySQL that handled registration for over 500 students.\n• Future: I want a first job where I can learn on real client projects with structured training, so I applied to TCS.",
                "key_points": ["Name and branch", "One project or core skill", "Genuine reason for choosing TCS"],
                "why_it_works": "Uses PPF structure to show current readiness, past learning, and genuine company alignment in under a minute.",
                "common_mistakes": ["Reading your resume line by line", "Starting with Class 10 marks"],
                "personalization_tips": "Replace the project name and tech stack with your actual final-year project."
            },
            "experienced": {
                "sample_response": "• Present: Over the last two years, I've worked as a backend developer focusing on Java enterprise services.\n• Past: I helped optimize our billing service, reducing batch runtime by 30% through index optimization.\n• Future: I want to join TCS to work on larger distributed BFSI systems and take on module ownership.",
                "key_points": ["2 years backend experience", "Batch runtime optimization (30%)", "BFSI domain aspiration"],
                "why_it_works": "Shows measurable engineering impact and clear motivation for scaling up within TCS enterprise projects.",
                "common_mistakes": ["Complaining about previous management", "Focusing on notice period rather than impact"],
                "personalization_tips": "State your actual years of experience and one concrete system metric you improved."
            },
            "technical": {
                "sample_response": "• Core Stack: My primary stack is Java, Spring Boot, and MySQL with a focus on RESTful design.\n• Implementation: In my event portal project, I designed normalized database tables and handled concurrent bookings with transactional integrity.\n• Learning Goal: TCS has mature enterprise pipelines and CI/CD workflows where I can master scalable engineering.",
                "key_points": ["Java, Spring Boot, MySQL stack", "Normalized schema & transactions", "Enterprise CI/CD and scalability"],
                "why_it_works": "Demonstrates technical precision and clear understanding of production engineering standards.",
                "common_mistakes": ["Listing frameworks you only watched tutorials on", "Ignoring database fundamentals"],
                "personalization_tips": "Mention the specific framework (Spring, Django, Express) you wrote tests for."
            },
            "simple": {
                "sample_response": "• Who I am: I am a final-year engineering student who likes solving real problems with code.\n• What I built: I created a simple website for our college fest that made student registrations fast and paperless.\n• Why TCS: TCS provides strong training for freshers, and I want to start my career learning the right way.",
                "key_points": ["Final-year student", "College fest website", "Appreciation for TCS training"],
                "why_it_works": "Friendly, conversational, and completely free of robotic memorized jargon.",
                "common_mistakes": ["Trying to sound overly formal", "Giving one-sentence answers"],
                "personalization_tips": "Share what inspired you to write your first program."
            },
            "professional": {
                "sample_response": "• Professional Summary: Final-year engineering student focused on software engineering quality and disciplined execution.\n• Project Track Record: Delivered a full-stack event management portal adhering to relational schema normalization and role-based access.\n• Value Alignment: Dedicated to bringing high integrity, clear communication, and adaptability to TCS client teams.",
                "key_points": ["Structured problem-solving", "Full-stack project delivery", "Tata values alignment"],
                "why_it_works": "Demonstrates corporate poise, professional etiquette, and respect for engineering processes.",
                "common_mistakes": ["Sounding rehearsed or stiff", "Using corporate buzzwords incorrectly"],
                "personalization_tips": "Connect your academic journey to Tata's core value of excellence."
            },
            "internship": {
                "sample_response": "• Academic Foundation: I'm a final-year student from Chennai with solid basics in Java and relational databases.\n• Self-Built Work: I don't have work experience yet, but I built a functional calculator and a class schedule site.\n• Eager Learner: I pick up new concepts quickly, follow documentation carefully, and TCS offers the ideal environment to learn properly.",
                "key_points": ["Final-year student", "Self-built calculator/class site", "Strong willingness to learn"],
                "why_it_works": "Directly uses the PDF's authentic student alternative. 100% genuine with zero fabricated experience.",
                "common_mistakes": ["Faking internship certificates", "Apologizing excessively for being a fresher"],
                "personalization_tips": "Mention any small tool or script you wrote during college."
            }
        }
    },
    {
        "id_code": "TCS-02",
        "text": "Why TCS?",
        "slug": "tcs-why-tcs",
        "category": "career-goals-fit",
        "company": "tcs",
        "is_star_method": False,
        "is_featured": True,
        "key_points": ["Variety of projects across banking, retail, healthcare", "Comprehensive initial training before deployment", "Long-term career growth"],
        "why_it_works": "Links specific company operational strengths to your personal career development without sounding like a generic flatterer.",
        "common_mistakes": ["Saying 'it is a big, safe company'", "Quoting revenue or employee numbers from unverified blogs", "Saying you applied because your friends did"],
        "personalization_tips": "Name one industry domain TCS works in (like banking or retail) that genuinely appeals to you.",
        "answers": {
            "fresher": {
                "sample_response": "• Domain Variety: TCS works with clients in banking, retail, and healthcare, so a fresher gets exposed to different systems early.\n• Solid Training: New joiners receive structured training before project allocation, which builds a strong technical base.\n• Career Stability: I want to build a long-term career where continuous learning is supported and rewarded.",
                "key_points": ["Multiple industry domains", "Structured fresher training", "Long-term career focus"],
                "why_it_works": "Shows you value foundational learning and researched TCS's business model.",
                "common_mistakes": ["Saying it is a big safe MNC", "Focusing on campus job security"],
                "personalization_tips": "Mention the domain (BFSI, life sciences) you are most curious about."
            },
            "experienced": {
                "sample_response": "• Global Reach: TCS manages mission-critical digital systems for global clients across 55 countries.\n• Cloud & AI Focus: With TCS's rapid investments in cloud migration and AI initiatives, it's the right ecosystem for my next step.\n• Internal Growth: Programs like Elevate and Wings reward engineers who master modern frameworks and deliver quality.",
                "key_points": ["Global client scale", "Cloud & AI investments", "Internal Elevate/Wings pathways"],
                "why_it_works": "Demonstrates awareness of TCS's enterprise scale and career acceleration programs.",
                "common_mistakes": ["Saying you want TCS just for onsite opportunities", "Badmouthing previous employer"],
                "personalization_tips": "Refer to an enterprise cloud or data initiative at TCS."
            },
            "technical": {
                "sample_response": "• Enterprise Engineering: TCS builds high-availability platforms with strict SLAs, security protocols, and fault-tolerance.\n• Modern Tech Stacks: The shift toward microservices, containerization, and hybrid cloud matches my technical goals.\n• Learning Architecture: I want to observe how senior architects design distributed systems that serve millions of transactions.",
                "key_points": ["Strict SLAs & security", "Microservices & containerization", "Distributed systems learning"],
                "why_it_works": "Appeals to interviewers looking for candidates eager to master complex backend architectures.",
                "common_mistakes": ["Claiming you will redesign TCS systems", "Ignoring maintenance realities"],
                "personalization_tips": "Mention a specific architectural pattern you want to see in action."
            },
            "simple": {
                "sample_response": "• Big Learning: TCS has projects across so many industries, giving me a chance to see different kinds of work.\n• Great Mentorship: Freshers get guided training before joining a team, which helps someone like me learn properly.\n• Respectable Culture: TCS has a supportive environment where hard work is recognized for years.",
                "key_points": ["Exposure to different work", "Guided training before projects", "Supportive environment"],
                "why_it_works": "Clear and natural language that reflects honest enthusiasm for joining.",
                "common_mistakes": ["Using complicated memorized words", "Saying TCS is easy to get into"],
                "personalization_tips": "Express what your family or seniors told you about the learning culture at TCS."
            },
            "professional": {
                "sample_response": "• Tata Heritage: TCS stands for ethical governance, integrity, and long-term client trust.\n• Enterprise Transformation: Leading major digital transformation programs across Fortune 500 organizations.\n• Mutual Alignment: My commitment to disciplined delivery and continuous improvement aligns with TCS corporate values.",
                "key_points": ["Tata values and governance", "Fortune 500 digital transformation", "Delivery discipline"],
                "why_it_works": "Respectful and mature, appealing to senior HR and managerial evaluators.",
                "common_mistakes": ["Reciting the company Wikipedia page", "Over-flattering"],
                "personalization_tips": "Highlight how Tata's community focus matches your personal principles."
            },
            "internship": {
                "sample_response": "• Comprehensive Onboarding: For someone starting out, having structured mentorship and clear initial milestones is critical.\n• Multiple Pathways: TCS offers growth across development, testing, and cloud operations based on aptitude.\n• Credible Start: Starting my software journey at TCS ensures I learn industry-standard development hygiene from day one.",
                "key_points": ["Structured onboarding", "Role flexibility", "Industry-standard development hygiene"],
                "why_it_works": "Authentic and grounded for candidates transitioning straight from college.",
                "common_mistakes": ["Demanding immediate development projects only", "Ignoring training importance"],
                "personalization_tips": "Focus on your readiness to be a dedicated student in the initial training program."
            }
        }
    },
    {
        "id_code": "TCS-03",
        "text": "Are you okay with relocating to any TCS location?",
        "slug": "tcs-relocation-policy",
        "category": "work-ethic-relocation",
        "company": "tcs",
        "is_star_method": False,
        "is_featured": True,
        "key_points": ["A clear, practical yes", "Not demanding or hesitant", "Focus on project readiness"],
        "why_it_works": "Directly addresses HR's core logistical concern. A clear yes builds immediate confidence.",
        "common_mistakes": ["Saying yes now and refusing after receiving the offer", "Demanding home city allocation", "Giving long excuses about parents"],
        "personalization_tips": "If you stayed in a college hostel, mention it as proof that you can adapt to new cities.",
        "answers": {
            "fresher": {
                "sample_response": "• Clear Agreement: Yes, I am ready to go wherever the project needs me.\n• Living Independence: I stayed in a hostel during my degree, so moving to a new city and managing daily life is comfortable for me.\n• Practical Planning: A little advance notice helps me arrange housing, but my location is fully flexible.",
                "key_points": ["Clear yes", "Hostel background proves adaptability", "Practical advance notice request"],
                "why_it_works": "Matches the PDF's primary sample response. Honest, practical, and non-demanding.",
                "common_mistakes": ["Saying yes and later declining", "Insisting on one city"],
                "personalization_tips": "Mention whether you have visited or lived in other cities before."
            },
            "experienced": {
                "sample_response": "• Professional Mobility: Yes, I understand enterprise delivery requires presence across key regional development centers.\n• Quick Onboarding: I have managed location transitions previously and can settle into new team rhythms rapidly.\n• Delivery First: My priority is meeting project milestones and supporting team deliverables effectively.",
                "key_points": ["Professional mobility", "Rapid settlement", "Milestone-driven focus"],
                "why_it_works": "Reassures HR that you are independent and will not have relocation delays.",
                "common_mistakes": ["Negotiating location during initial HR screening", "Expressing reluctance"],
                "personalization_tips": "State that you have all documents and living arrangements planned."
            },
            "technical": {
                "sample_response": "• Engineering Priority: Yes, software engineering outcomes remain my priority regardless of physical office coordinates.\n• Seamless Transition: I adapt quickly to local lab setups, network environments, and sprint cadence.\n• Total Flexibility: Ready to report to any designated TCS campus as required by project architecture.",
                "key_points": ["Outcome-oriented", "Fast lab/network setup", "Campus flexibility"],
                "why_it_works": "Demonstrates focus on engineering work over personal logistics.",
                "common_mistakes": ["Asking about commute hours before offer", "Conditioning on city tier"],
                "personalization_tips": "Highlight your ability to work smoothly across distributed time zones."
            },
            "simple": {
                "sample_response": "• Direct Yes: Yes, I am happy to move to any TCS office in India.\n• Easy Adjustment: I enjoy meeting new people and experiencing new cities, so moving is an exciting opportunity for me.\n• Career First: Learning on a solid project is my top priority right now.",
                "key_points": ["Happy to move anywhere", "Excited about new cities", "Learning priority"],
                "why_it_works": "Upbeat, polite, and reassuring to the interviewer.",
                "common_mistakes": ["Hesitating or pausing before answering", "Asking about food or climate"],
                "personalization_tips": "Mention your enthusiasm for seeing new parts of the country."
            },
            "professional": {
                "sample_response": "• Enterprise Commitment: Yes, geographic flexibility is a standard requirement for global IT services.\n• Policy Alignment: I respect TCS deployment policies and am prepared to join the assigned location as scheduled.\n• Smooth Relocation: Ready to complete accommodation arrangements within the allotted joining window.",
                "key_points": ["Respect for company deployment policies", "Schedule adherence", "Timely accommodation setup"],
                "why_it_works": "Shows executive polish and understanding of corporate logistics.",
                "common_mistakes": ["Sounding forced or unenthusiastic", "Asking for special allowances"],
                "personalization_tips": "State your commitment to company guidelines."
            },
            "internship": {
                "sample_response": "• Eager to Relocate: Yes, moving to an IT hub like Pune, Bengaluru, or Chennai would be a wonderful opportunity for me.\n• Family Support: My parents are fully supportive of my moving for work.\n• Ready to Join: I am prepared to relocate as soon as training dates are announced.",
                "key_points": ["Enthusiasm for IT hubs", "Complete family backing", "Prepared for training schedule"],
                "why_it_works": "Directly eliminates common HR worries regarding parental hesitation for freshers.",
                "common_mistakes": ["Saying 'my parents will decide'", "Showing anxiety about living alone"],
                "personalization_tips": "Confirm that your family is supportive of your relocation."
            }
        }
    },
    {
        "id_code": "TCS-04",
        "text": "What do you know about the Ninja, Digital and Prime tracks?",
        "slug": "tcs-ninja-digital-prime-tracks",
        "category": "career-goals-fit",
        "company": "tcs",
        "is_star_method": False,
        "is_featured": False,
        "key_points": ["Score in NQT determines track", "Ninja is main entry, Digital and Prime are advanced", "Own your attempted section and stay open"],
        "why_it_works": "Demonstrates factual awareness of the hiring funnel without quoting speculative CTC numbers.",
        "common_mistakes": ["Quoting salary packages from random unverified websites", "Disparaging the Ninja track", "Sounding entitled"],
        "personalization_tips": "Honestly state whether you attempted the Foundation or Advanced section in your NQT.",
        "answers": {
            "fresher": {
                "sample_response": "• Score-Based Tracks: As far as I know, the NQT score decides the track. Ninja is the main entry track, while Digital and Prime recognize higher scores on the advanced section.\n• My Attempt: I attempted the [Foundation/Advanced] section and gave it my best effort.\n• Open Mindset: I am happy to learn wherever I am placed and use internal exams like Wings to grow.",
                "key_points": ["NQT score decides track", "Own attempted section", "Growth through internal exams"],
                "why_it_works": "Accurately matches the PDF sample response. Objective, honest, and humble.",
                "common_mistakes": ["Arguing about why you deserve Prime", "Quoting fake salary figures"],
                "personalization_tips": "Specify if you attempted the Advanced coding challenge in NQT."
            },
            "experienced": {
                "sample_response": "• Talent Differentiation: TCS segments fresher hiring based on algorithmic capability and problem-solving depth.\n• Continuous Elevation: What is great is that Ninja engineers can upgrade to Digital and Prime through internal Wings assessments.\n• Merit-Based Culture: It rewards developers who keep upskilling in modern technologies on their own time.",
                "key_points": ["Algorithmic depth", "Internal Wings upgrade path", "Merit-based upskilling"],
                "why_it_works": "Shows insight into TCS's talent progression model.",
                "common_mistakes": ["Dismissing the Ninja track as lower tier", "Claiming tracks do not matter"],
                "personalization_tips": "Mention your focus on clearing internal certifications."
            },
            "technical": {
                "sample_response": "• Advanced Assessment: The Digital and Prime tracks evaluate advanced data structures, algorithmic complexity, and system logic.\n• Project Scope: These tracks typically align candidates with cloud-native development, AI, and architecture teams.\n• Upskilling Focus: I consistently practice coding challenges to maintain the standards expected in advanced tracks.",
                "key_points": ["Advanced data structures & complexity", "Cloud-native & AI project alignment", "Continuous coding practice"],
                "why_it_works": "Appeals to technical interviewers looking for coding rigor.",
                "common_mistakes": ["Overcomplicating the explanation", "Bragging about competitive programming ratings"],
                "personalization_tips": "Mention platforms like LeetCode or HackerRank where you practice."
            },
            "simple": {
                "sample_response": "• Clear System: Ninja is the core fresher track, and Digital and Prime are for candidates who score high on the advanced coding problems.\n• My Position: I did my best in the test and I am ready to start in whatever track TCS offers me.\n• Learning First: The most important thing for me is getting into TCS and doing good work.",
                "key_points": ["Ninja is core, Digital/Prime are advanced", "Happy with any assigned track", "Work quality focus"],
                "why_it_works": "Direct, modest, and positive.",
                "common_mistakes": ["Sounding disappointed with your track", "Making excuses for test scores"],
                "personalization_tips": "State your commitment to doing your best from day one."
            },
            "professional": {
                "sample_response": "• Strategic Hiring: TCS provides differentiated career pathways to identify and nurture high-aptitude engineering talent.\n• Operational Value: Every track plays a vital role in client delivery and organizational success.\n• Long-Term Outlook: Committed to maximizing my contributions in my assigned track while working towards advanced internal milestones.",
                "key_points": ["Strategic talent pathways", "Value across all tracks", "Long-term internal milestones"],
                "why_it_works": "Highlights maturity and organizational alignment.",
                "common_mistakes": ["Using colloquial phrases", "Comparing tracks only by money"],
                "personalization_tips": "Mention your goal of clearing internal Elevate assessments."
            },
            "internship": {
                "sample_response": "• Track Structure: I understand the tracks are based on NQT performance, with Ninja being the foundational entry path.\n• Focus on Learning: For a fresher, starting in any track at TCS gives access to top-tier industrial training.\n• Ready to Learn: I am eager to join the training program and prove myself through consistent effort.",
                "key_points": ["NQT-based structure", "High value of TCS training", "Effort-driven mindset"],
                "why_it_works": "Respectful and grounded, perfect for fresh campus applicants.",
                "common_mistakes": ["Pretending to know secret hiring rules", "Quoting unverified social media rumors"],
                "personalization_tips": "State your enthusiasm for the learning portal access upon joining."
            }
        }
    },
    {
        "id_code": "TCS-05",
        "text": "What is your biggest strength?",
        "slug": "tcs-biggest-strength",
        "category": "personal-background",
        "company": "tcs",
        "is_star_method": False,
        "is_featured": True,
        "key_points": ["One strength plus one small real story", "Calm debugging under pressure", "Evidence over claims"],
        "why_it_works": "Follows Claim + Proof. Backing a single strength with a real debugging story is 10x more convincing than listing five buzzwords.",
        "common_mistakes": ["Listing five strengths with no proof", "Saying 'I am a perfectionist'", "Claiming something you cannot demonstrate"],
        "personalization_tips": "Think of one specific moment in a lab or project where something broke and you stayed calm to fix it.",
        "answers": {
            "fresher": {
                "sample_response": "• Core Strength: I stay calm when something breaks instead of panicking.\n• Real Example: In our final project demo, our database connection failed twice right before our turn.\n• Result: I checked the configuration step by step and discovered an incorrect port number. I enjoy that kind of methodical debugging.",
                "key_points": ["Calm under pressure", "Database port error example", "Enjoys methodical debugging"],
                "why_it_works": "Matches PDF verbatim. Concrete, believable, and showcases problem-solving composure.",
                "common_mistakes": ["Claiming 'hardworking, honest, punctual' with zero examples", "Pretending you never fail"],
                "personalization_tips": "Use your own debugging or project troubleshooting experience."
            },
            "experienced": {
                "sample_response": "• Core Strength: Fast, systematic root-cause analysis during production issues.\n• Real Example: When an API endpoint failed during a release test, I traced logs through the gateway rather than guessing code changes.\n• Result: Found an unhandled null payload from a legacy third-party service and patched it within 30 minutes.",
                "key_points": ["Root-cause analysis", "Log tracing over guessing", "Quick patch delivery"],
                "why_it_works": "Demonstrates engineering maturity and production debugging discipline.",
                "common_mistakes": ["Exaggerating the financial impact of the bug", "Blaming teammates"],
                "personalization_tips": "Mention a tool you use for troubleshooting like Postman or log monitors."
            },
            "technical": {
                "sample_response": "• Core Strength: Structured troubleshooting and reading technical documentation carefully.\n• Real Example: While configuring JWT authentication, I spent three hours reading official docs to solve a token validation mismatch.\n• Result: Configured the claims correctly without relying on copy-pasting unverified code from forums.",
                "key_points": ["Reading official docs", "JWT auth troubleshooting", "Understanding over copy-pasting"],
                "why_it_works": "Recruiters love engineers who read documentation rather than blindly pasting StackOverflow snippets.",
                "common_mistakes": ["Listing generic tools without depth", "Dismissing documentation"],
                "personalization_tips": "Mention a specific library or framework documentation you relied on."
            },
            "simple": {
                "sample_response": "• My Strength: I am very patient when solving tricky errors.\n• Real Example: When my code threw an error I had never seen, I did not give up. I searched the error line and tested small inputs until it worked.\n• Result: That patience helps me learn difficult concepts without getting frustrated.",
                "key_points": ["Patience with tricky errors", "Testing small inputs", "Not getting frustrated"],
                "why_it_works": "Honest, human, and easy to speak naturally.",
                "common_mistakes": ["Trying to sound like an expert", "Memorizing lines you stumble over"],
                "personalization_tips": "Tell a brief true story of an error you solved by yourself."
            },
            "professional": {
                "sample_response": "• Professional Strength: Disciplined execution and dependable follow-through.\n• Real Example: In team college projects, I took ownership of tracking deadlines and documenting module interfaces.\n• Result: Our group submitted two days before the deadline with zero documentation gaps.",
                "key_points": ["Disciplined execution", "Deadlines and module documentation", "Early submission"],
                "why_it_works": "Highlights organizational skills and team reliability.",
                "common_mistakes": ["Focusing only on technical skills and ignoring soft skills", "Over-talking"],
                "personalization_tips": "Reference your role in keeping team deliverables organized."
            },
            "internship": {
                "sample_response": "• Core Strength: High teachability and listening carefully before acting.\n• Real Example: When my professor pointed out errors in my code structure, I noted down every point and refactored the functions the same evening.\n• Result: The second version was approved immediately. I take constructive feedback very seriously.",
                "key_points": ["High teachability", "Noting feedback and refactoring immediately", "Constructive attitude"],
                "why_it_works": "Interviewers prioritize coachability and good attitude in entry-level hires.",
                "common_mistakes": ["Defending your mistakes", "Claiming you rarely need feedback"],
                "personalization_tips": "Mention an instance where advice from a senior helped you improve."
            }
        }
    }
]

with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(questions, f, indent=2)

print(f"make_tcs.py wrote {len(questions)} questions to {OUT_PATH}")
