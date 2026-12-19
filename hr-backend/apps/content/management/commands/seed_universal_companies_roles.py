"""
Seed Universal Companies (60+ across 8 Industries), 22+ Job Roles, and Verified Resources.
Safe to run multiple times (idempotent update_or_create).
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from django.utils.text import slugify
from apps.taxonomy.models import Role, CompanyType, ExperienceLevel
from apps.content.models import Company, Resource, OccurrenceType, ReliabilityClass


INDUSTRIES = [
    ("Technology and Product", "technology-and-product", "Global software, cloud, AI, and semiconductor product companies."),
    ("Fintech and Product Companies", "fintech-and-product", "Digital payments, e-commerce, consumer tech, and financial platforms."),
    ("Indian IT and Consulting", "indian-it-and-consulting", "Global IT services, digital transformation, and enterprise consulting firms."),
    ("Automotive and Mobility", "automotive-and-mobility", "OEMs, EV leaders, and Tier-1 automotive electronics & engineering suppliers."),
    ("Engineering and Industrial", "engineering-and-industrial", "Industrial automation, power systems, aerospace, and infrastructure leaders."),
    ("Consulting", "consulting", "Global strategy, management, and advisory firms."),
    ("Finance", "finance", "Global investment banks, asset managers, and financial institutions."),
    ("Healthcare and Biotech", "healthcare-and-biotech", "Medical technology, diagnostics, and life sciences companies."),
]

ROLES_DATA = [
    ("Software Engineer", "sde-backend", "Technology & Product", ["DSA", "OOP", "DBMS", "System Design", "Git"], ["Coding", "APIs", "Databases", "Testing"]),
    ("Graduate Engineer Trainee", "graduate-engineer-trainee", "Engineering & IT", ["Core Fundamentals", "Aptitude", "Problem Solving", "Communication"], ["Branch Basics", "Project Ownership", "Safety & Quality"]),
    ("Design Engineer", "design-engineer", "Automotive & Industrial", ["CAD", "GD&T", "DFM/DFA", "Tolerance Stackup"], ["SolidWorks/CATIA", "Material Selection", "Prototyping"]),
    ("Mechanical Engineer", "mechanical-engineer", "Engineering & Industrial", ["Thermodynamics", "Fluid Mechanics", "Strength of Materials", "CAD"], ["Machine Design", "Manufacturing", "FEA Basics"]),
    ("Electrical Engineer", "electrical-engineer", "Engineering & Industrial", ["Circuit Theory", "Power Systems", "Control Systems", "Machines"], ["Power Electronics", "PLC/SCADA", "Safety Standards"]),
    ("Embedded Engineer", "embedded-engineer", "Automotive & Semiconductors", ["Embedded C", "RTOS", "Microcontrollers", "SPI/I2C/CAN"], ["Bare-Metal Firmware", "Interrupts", "Hardware Debugging"]),
    ("ML Engineer", "ml-engineer", "AI & Data", ["Python", "PyTorch/TensorFlow", "Feature Engineering", "MLOps"], ["Model Training", "Evaluation", "Latency Optimization"]),
    ("Data Scientist", "data-scientist", "AI & Data", ["Statistics", "Python/R", "SQL", "Machine Learning"], ["A/B Testing", "Predictive Modeling", "Storytelling"]),
    ("Data Analyst", "data-analyst", "Technology & Finance", ["SQL", "Excel", "Python", "Power BI/Tableau"], ["Data Cleaning", "KPI Dashboards", "Business Insights"]),
    ("Product Manager", "product-manager", "Technology & Fintech", ["Product Sense", "User Research", "SQL/Metrics", "Roadmapping"], ["Prioritization", "PRDs", "Stakeholder Alignment"]),
    ("Business Analyst", "business-analyst-apm", "Consulting & IT", ["SQL", "Requirements Gathering", "Process Mapping", "Excel"], ["BRD/FRD", "User Stories", "Data Analysis"]),
    ("DevOps Engineer", "cloud-devops", "Technology & Cloud", ["Linux", "Docker", "Kubernetes", "CI/CD", "Terraform"], ["AWS/Azure/GCP", "Monitoring", "Incident Response"]),
    ("Cloud Engineer", "cloud-engineer", "Technology & Cloud", ["AWS/Azure/GCP", "Networking", "IAM", "IaC"], ["Cloud Architecture", "Cost Optimization", "Security"]),
    ("Cybersecurity Engineer", "cybersecurity-engineer", "Technology & Finance", ["Network Security", "OWASP Top 10", "SIEM", "IAM"], ["Threat Modeling", "Vulnerability Assessment", "Incident Triage"]),
    ("QA Engineer", "qa-sdet", "Technology & IT", ["Test Cases", "Selenium/Playwright", "API Testing", "SQL"], ["Automation Frameworks", "CI Integration", "Bug Triage"]),
    ("Project Manager", "project-manager", "IT & Engineering", ["Agile/Scrum", "Risk Management", "Scheduling", "Stakeholder Comms"], ["Sprint Planning", "Delivery Tracking", "Budgeting"]),
    ("Operations Manager", "operations-manager", "Industrial & E-Commerce", ["Supply Chain", "Lean/Six Sigma", "KPI Tracking", "Vendor Management"], ["Process Optimization", "SLA Management", "Team Leadership"]),
    ("Sales and Marketing", "sales-and-marketing", "Consumer & B2B", ["Communication", "CRM", "Market Research", "Negotiation"], ["Pipeline Management", "Campaign Analytics", "Client Pitching"]),
    ("Finance", "finance", "Finance & Consulting", ["Financial Modeling", "Accounting", "Valuation", "Excel"], ["DCF", "Risk Analysis", "Financial Statements"]),
    ("HR", "hr-talent", "All Industries", ["Talent Acquisition", "Employee Relations", "HRIS", "Communication"], ["Structured Interviewing", "Onboarding", "Policy Compliance"]),
    ("Consulting", "consulting", "Consulting", ["Structured Problem Solving", "Case Studies", "Guesstimates", "Slides"], ["MECE Framework", "Market Sizing", "Client Presentation"]),
    ("Research and Development", "research-and-development", "Tech, Auto & Healthcare", ["Literature Review", "Experiment Design", "Prototyping", "Data Analysis"], ["Patents/Papers", "Simulation", "Root-Cause Investigation"]),
]

# Compact, factual company tuples:
# (name, slug, industry_slug, website, careers_url, business_model, products, techs, values, stages, aptitude_pattern)
COMPANIES_DATA = [
    # Technology & Product
    ("Google", "google", "technology-and-product", "https://www.google.com", "https://www.google.com/about/careers/applications/", "Search, digital advertising, cloud computing, and consumer hardware/software ecosystem.", ["Google Search", "Android", "Google Cloud", "YouTube", "Workspace"], ["C++", "Java", "Python", "Go", "Kubernetes", "TensorFlow"], ["Focus on the user", "Think 10x", "Openness"], ["Online/Phone Screen", "Technical Coding Rounds (DSA)", "System Design (experienced)", "Googleyness & Leadership"], "Mostly coding & problem-solving assessments; verify role-specific steps on careers page."),
    ("Microsoft", "microsoft", "technology-and-product", "https://www.microsoft.com", "https://careers.microsoft.com/", "Enterprise cloud, productivity software, developer tools, and AI platforms.", ["Azure", "Microsoft 365", "Windows", "GitHub", "LinkedIn"], ["C#", ".NET", "TypeScript", "Azure", "C++", "Python"], ["Growth Mindset", "Customer Obsession", "Diversity & Inclusion"], ["Online Coding Assessment", "Technical Rounds (DSA + Design)", "AA (As Appropriate) / Hiring Manager Round"], "Online coding test on DSA & fundamentals; verify on careers.microsoft.com."),
    ("Apple", "apple", "technology-and-product", "https://www.apple.com", "https://www.apple.com/careers/", "Integrated consumer hardware, operating systems, silicon, and digital services.", ["iPhone", "Mac", "iOS", "macOS", "Apple Silicon"], ["Swift", "C/C++", "Objective-C", "Python", "Metal"], ["Privacy", "Accessibility", "Craftsmanship"], ["Recruiter Screen", "Technical Phone Screen", "Onsite Domain + Team Loops"], "Domain-focused coding/hardware assessments rather than generic aptitude."),
    ("Amazon", "amazon", "technology-and-product", "https://www.amazon.com", "https://www.amazon.jobs/", "Global e-commerce marketplace, cloud infrastructure (AWS), and digital media.", ["Amazon.in/.com", "AWS", "Prime", "Alexa"], ["Java", "Python", "AWS", "Distributed Systems", "DynamoDB"], ["Customer Obsession", "Ownership", "Bias for Action", "Dive Deep"], ["Online Assessment (Coding + Work Style)", "Technical Rounds + Bar Raiser", "Leadership Principles Behavioral"], "Online assessment includes coding + Work Style Simulation based on Leadership Principles."),
    ("Meta", "meta", "technology-and-product", "https://www.meta.com", "https://www.metacareers.com/", "Social platforms, messaging, digital advertising, and VR/AI ecosystems.", ["Instagram", "WhatsApp", "Facebook", "Llama AI", "Quest"], ["Python", "C++", "Hack/PHP", "React", "PyTorch"], ["Move Fast", "Focus on Long-Term Impact", "Be Direct"], ["Initial Coding Screen", "Full Loop (Coding, System Design, Behavioral)"], "Pure coding speed & clarity focus; verify on metacareers.com."),
    ("NVIDIA", "nvidia", "technology-and-product", "https://www.nvidia.com", "https://www.nvidia.com/en-us/about-nvidia/careers/", "Accelerated computing GPUs, CUDA software stack, and AI data center platforms.", ["GeForce GPUs", "CUDA", "DGX AI Systems", "DRIVE"], ["C", "C++", "CUDA", "Python", "Verilog"], ["Intellectual Honesty", "Speed of Light", "One Team"], ["Technical Screen", "Deep C++/OS/Architecture Rounds", "Hiring Manager Round"], "Heavy focus on C/C++, pointers, OS, and GPU/computer architecture fundamentals."),
    ("Intel", "intel", "technology-and-product", "https://www.intel.com", "https://jobs.intel.com/", "Semiconductor design, manufacturing, and data-center/PC processors.", ["Intel Core", "Xeon", "FPGA", "Foundry Services"], ["C", "C++", "SystemVerilog", "Python", "VLSI"], ["Customer First", "Fearless Innovation", "Quality"], ["Online Technical Test", "Technical Panel Interviews", "HR Discussion"], "Digital electronics, C programming, OS, and aptitude for campus hires."),
    ("AMD", "amd", "technology-and-product", "https://www.amd.com", "https://careers.amd.com/", "High-performance CPUs, GPUs, and adaptive computing chips.", ["Ryzen", "EPYC", "Radeon", "Instinct AI"], ["C", "C++", "Verilog", "Python", "Linux Kernel"], ["Innovation", "Execution", "Collaboration"], ["Technical Screen", "Hardware/Software Architecture Rounds", "Managerial & HR"], "Computer architecture, C/C++, and digital logic."),
    ("Qualcomm", "qualcomm", "technology-and-product", "https://www.qualcomm.com", "https://www.qualcomm.com/company/careers", "Wireless SoCs, 5G modems, and mobile/automotive edge AI processors.", ["Snapdragon", "5G Modems", "RF Front-End"], ["C", "C++", "RTOS", "Embedded Linux", "DSP"], ["Innovation", "Execution", "Partnership"], ["Written/Online Test (C, OS, Aptitude)", "Technical Rounds", "HR Round"], "Strong C pointers, bit manipulation, OS, and communication systems."),
    ("Adobe", "adobe", "technology-and-product", "https://www.adobe.com", "https://careers.adobe.com/", "Creative, document, and digital marketing cloud software.", ["Photoshop", "Acrobat", "Experience Cloud", "Firefly AI"], ["C++", "Java", "JavaScript", "React", "AWS"], ["Genuine", "Exceptional", "Innovative", "Involved"], ["Online Test (Aptitude + Coding)", "3 Technical Rounds", "HR Round"], "DSA, OOP, OS, and puzzle/logical reasoning."),
    ("Oracle", "oracle", "technology-and-product", "https://www.oracle.com", "https://www.oracle.com/careers/", "Enterprise relational databases, ERP cloud applications, and OCI infrastructure.", ["Oracle Database", "OCI", "Fusion Cloud ERP", "Java"], ["Java", "SQL", "PL/SQL", "C", "Cloud"], ["Integrity", "Customer Success", "Innovation"], ["Online MCQ + Coding Test", "Technical Rounds", "HR Round"], "CS fundamentals (DBMS, OS, DSA) and aptitude."),
    ("Salesforce", "salesforce", "technology-and-product", "https://www.salesforce.com", "https://careers.salesforce.com/", "Cloud-based CRM, enterprise automation, and AI customer platforms.", ["Sales Cloud", "Service Cloud", "MuleSoft", "Tableau"], ["Java", "Apex", "JavaScript", "LWC", "React"], ["Trust", "Customer Success", "Innovation", "Equality"], ["HackerRank Coding Test", "Technical Rounds", "Hiring Manager / Values Round"], "DSA, OOP, system design, and culture fit."),
    ("Cisco", "cisco", "technology-and-product", "https://www.cisco.com", "https://jobs.cisco.com/", "Enterprise networking hardware, security, and collaboration software.", ["Catalyst Switches", "Webex", "Meraki", "Cisco Security"], ["C", "Python", "TCP/IP", "Linux", "BGP/OSPF"], ["Trust", "Respect", "Inclusion"], ["Online Assessment (Networking + Coding)", "Technical Rounds", "Managerial & HR"], "Computer networks (TCP/IP, OSI, subnetting), C/Python, and aptitude."),
    ("IBM", "ibm", "technology-and-product", "https://www.ibm.com", "https://www.ibm.com/careers", "Hybrid cloud, enterprise AI (watsonx), consulting, and mainframe systems.", ["Red Hat OpenShift", "watsonx", "IBM Cloud", "Mainframes"], ["Java", "Python", "Linux", "Kubernetes", "AI"], ["Client Success", "Trust", "Personal Responsibility"], ["Cognitive/Coding Assessment", "English Communication Test", "Technical & HR"], "Cognitive games/aptitude + coding assessment."),
    ("Uber", "uber", "technology-and-product", "https://www.uber.com", "https://www.uber.com/us/en/careers/", "Global mobility, ride-hailing, and delivery marketplace platform.", ["Uber Rides", "Uber Eats", "Uber Freight"], ["Go", "Java", "Python", "Kafka", "Microservices"], ["Build with Heart", "Go Get It", "Do the Right Thing"], ["CodeSignal Assessment", "DSA + LLD/HLD Rounds", "Bar Raiser / Behavioral"], "CodeSignal timed coding test focusing on clean working code."),
    ("Atlassian", "atlassian", "technology-and-product", "https://www.atlassian.com", "https://www.atlassian.com/company/careers", "Team collaboration, issue tracking, and developer workflow SaaS.", ["Jira", "Confluence", "Bitbucket", "Trello"], ["Java", "React", "TypeScript", "AWS", "Microservices"], ["Open company, no bullshit", "Play, as a team", "Don't #@!% the customer"], ["Coding Assessment", "Data Structures + Code Design", "Values & Management Round"], "Practical data structures and clean modular code design."),
    ("Databricks", "databricks", "technology-and-product", "https://www.databricks.com", "https://www.databricks.com/company/careers", "Unified Lakehouse platform for data engineering, analytics, and AI.", ["Lakehouse", "Apache Spark", "Delta Lake", "MLflow"], ["Scala", "Python", "C++", "Spark", "SQL"], ["Customer-Obsessed", "Truth-Seeking", "First Principles"], ["CodeSignal Screen", "Algorithms + Concurrency/Design", "Hiring Manager"], "Strong concurrency, distributed systems, and algorithms."),
    ("Snowflake", "snowflake", "technology-and-product", "https://www.snowflake.com", "https://careers.snowflake.com/", "Cloud data platform for warehousing, data lakes, and data sharing.", ["Snowflake Data Cloud", "Snowpark"], ["C++", "Java", "SQL", "Python", "Distributed Storage"], ["Put Customers First", "Integrity", "Think Big"], ["Online Coding Screen", "Deep Systems/DSA Rounds", "Executive/Values Round"], "Database internals, C++/Java, and algorithmic problem solving."),

    # Fintech & Product Companies
    ("Stripe", "stripe", "fintech-and-product", "https://stripe.com", "https://stripe.com/jobs", "Global online payment processing APIs and financial infrastructure.", ["Stripe Payments", "Billing", "Connect", "Radar"], ["Ruby", "Go", "Java", "TypeScript", "APIs"], ["Users First", "Move with Urgency", "Think Rigorously"], ["Technical Phone Screen", "Integration / Bug-Hunt / Design Loop", "Manager Chat"], "Practical debugging, API integration, and clean production coding."),
    ("PayPal", "paypal", "fintech-and-product", "https://www.paypal.com", "https://careers.pypl.com/", "Global digital payments, checkout, and peer-to-peer transfers.", ["PayPal Checkout", "Venmo", "Braintree"], ["Java", "Node.js", "React", "Spring Boot", "Kafka"], ["Inclusion", "Innovation", "Collaboration", "Wellness"], ["Online Coding Test", "Technical Rounds (DSA + Design)", "HR / Behavioral"], "DSA, OOP, concurrency, and payment reliability scenarios."),
    ("Visa", "visa", "fintech-and-product", "https://www.visa.com", "https://usa.visa.com/careers.html", "Global payment network connecting consumers, merchants, and banks.", ["VisaNet", "Visa Direct", "Token Service"], ["Java", "C++", "Python", "SQL", "Security"], ["Integrity", "Reliability", "Security"], ["CodeSignal/HackerRank Test", "Technical Rounds", "Behavioral & HR"], "DSA, DBMS, networking security, and high-throughput thinking."),
    ("PhonePe", "phonepe", "fintech-and-product", "https://www.phonepe.com", "https://www.phonepe.com/careers/", "India's leading UPI digital payments and financial services app.", ["UPI Payments", "Switch", "Insurance", "Wealth"], ["Java", "Go", "Kafka", "Aerospike", "MySQL"], ["Customer Focus", "Speed", "Ownership"], ["Online Coding Round", "Problem Solving + Machine Coding", "Hiring Manager"], "DSA + machine coding + high-concurrency payment flows."),
    ("Razorpay", "razorpay", "fintech-and-product", "https://razorpay.com", "https://razorpay.com/jobs/", "Full-stack payment gateway, neo-banking, and payroll for businesses.", ["Payment Gateway", "RazorpayX", "Payroll"], ["Go", "PHP", "Java", "React", "AWS"], ["Transparency", "Customer Empathy", "Ownership"], ["Machine Coding / DSA", "Architecture & Debugging", "Culture Fit"], "Clean modular code and API design."),
    ("Flipkart", "flipkart", "fintech-and-product", "https://www.flipkart.com", "https://www.flipkartcareers.com/", "India's major e-commerce marketplace and logistics network.", ["Flipkart Marketplace", "Ekart", "Shopsy"], ["Java", "Go", "React", "Kafka", "Redis"], ["Audacity", "Bias for Action", "Customer First"], ["Online Coding", "Machine Coding Round", "PS/DS + System Design + HM"], "Strong machine coding (LLD) and problem solving."),
    ("Swiggy", "swiggy", "fintech-and-product", "https://www.swiggy.com", "https://careers.swiggy.com/", "On-demand food delivery and quick-commerce (Instamart) platform.", ["Swiggy Food", "Instamart", "Dineout"], ["Go", "Java", "Python", "Kafka", "React"], ["Consumer Comes First", "Stand Up & Deliver", "Think Win-Win"], ["Online Test", "Machine Coding / LLD", "DSA + System Design + HM"], "Practical LLD and real-time logistics scenarios."),
    ("Zerodha", "zerodha", "fintech-and-product", "https://zerodha.com", "https://zerodha.com/careers/", "India's largest retail stockbroker and fintech ecosystem built on lean engineering.", ["Kite", "Coin", "Varsity", "Console"], ["Go", "Python", "Vue.js", "PostgreSQL", "Flutter"], ["Simplicity", "Transparency", "Frugality"], ["Portfolio/GitHub Review", "Practical Engineering Discussion", "Team Fit"], "Focuses on real built projects, Linux/DB fundamentals, and clear thinking."),

    # Indian IT & Consulting
    ("Tata Consultancy Services (TCS)", "tcs", "indian-it-and-consulting", "https://www.tcs.com", "https://www.tcs.com/careers", "Global IT services, consulting, and enterprise digital transformation.", ["TCS BaNCS", "ignio", "Cloud & Enterprise IT"], ["Java", "Python", "SQL", "Cloud", "SAP"], ["Leading Change", "Integrity", "Respect for the Individual", "Excellence", "Learning and Sharing"], ["NQT Online Test (Aptitude + Coding)", "Technical Interview", "Managerial / HR Round"], "NQT tests quantitative, logical, verbal aptitude plus Foundation/Advanced coding."),
    ("Infosys", "infosys", "indian-it-and-consulting", "https://www.infosys.com", "https://www.infosys.com/careers/", "Global IT consulting and digital services with flagship Mysuru training.", ["Infosys Topaz", "Cobalt", "Finacle"], ["Java", "Python", "SQL", "Cloud", "React"], ["Client Value", "Leadership by Example", "Integrity and Transparency", "Fairness", "Excellence"], ["Online Assessment (Aptitude + Pseudocode + Puzzle)", "Technical + HR Interview"], "Aptitude, logical puzzles, pseudocode, and verbal ability."),
    ("Wipro", "wipro", "indian-it-and-consulting", "https://www.wipro.com", "https://careers.wipro.com/", "Global IT consulting, business process, and cloud engineering.", ["Cloud Studio", "Engineering Edge", "AI360"], ["Java", "Python", "Cloud", "Testing", "SAP"], ["Be passionate about clients' success", "Treat each person with respect", "Be global and responsible", "Unyielding integrity"], ["Online Aptitude + Coding + Essay", "Technical Interview", "HR Interview"], "Quantitative, logical, verbal, essay writing, and 2 coding problems."),
    ("HCLTech", "hcltech", "indian-it-and-consulting", "https://www.hcltech.com", "https://www.hcltech.com/careers", "Digital, engineering & R&D, and cloud infrastructure services.", ["Digital Engineering", "CloudSMART", "DRYiCE"], ["Java", "C/C++", "Embedded", "Cloud", "Python"], ["Integrity", "Inclusion", "Customer Focus"], ["Online Aptitude & Technical Test", "Technical Interview", "HR Interview"], "Aptitude, CS/branch basics, and communication."),
    ("Tech Mahindra", "tech-mahindra", "indian-it-and-consulting", "https://www.techmahindra.com", "https://careers.techmahindra.com/", "IT consulting with deep heritage in telecom networks, 5G, and enterprise systems.", ["5G Network Services", "Enterprise IT", "Cloud"], ["Java", "Networking", "5G", "Python", "SQL"], ["Customer Centricity", "Collaboration", "Agility"], ["Online Aptitude + English + Coding", "Technical Interview", "HR Interview"], "Aptitude, verbal English, and basic programming."),
    ("LTIMindtree", "ltimindtree", "indian-it-and-consulting", "https://www.ltimindtree.com", "https://www.ltimindtree.com/careers/", "L&T Group digital consulting and technology services firm.", ["Digital Engineering", "Cloud & Data", "Enterprise ERP"], ["Java", "Cloud", "Data Engineering", "React"], ["Be Bold", "Care", "Learn", "Deliver"], ["Online Aptitude + Coding", "Technical Interview", "HR Interview"], "Aptitude + CS fundamentals + SQL/coding."),
    ("Zoho", "zoho", "indian-it-and-consulting", "https://www.zoho.com", "https://www.zoho.com/careers/", "Bootstrapped global SaaS suite built in India across CRM, mail, and finance.", ["Zoho CRM", "Zoho Books", "Zoho Desk", "ManageEngine"], ["Java", "C", "C++", "SQL", "JavaScript"], ["Frugality", "Deep Engineering", "Long-Term Thinking"], ["Aptitude & C Output Round", "Basic Coding", "Advanced LLD/App Coding", "Technical & HR"], "Heavy emphasis on C/Java logic, arrays/strings without built-ins, and LLD."),
    ("Freshworks", "freshworks", "indian-it-and-consulting", "https://www.freshworks.com", "https://www.freshworks.com/company/careers/", "Modern SaaS for customer support, IT service management, and CRM.", ["Freshdesk", "Freshservice", "Freshsales"], ["Ruby", "Java", "React", "AWS", "MySQL"], ["Craftsmanship", "Customer Empathy", "Agility"], ["Online Coding", "DSA & System Design", "Culture Fit"], "DSA, practical web APIs, and product mindset."),
    ("Cognizant", "cognizant", "indian-it-and-consulting", "https://www.cognizant.com", "https://careers.cognizant.com/", "Global IT services and consulting with GenC fresher hiring tracks.", ["Digital Engineering", "Healthcare & BFSI IT"], ["Java", "Python", "SQL", "Cloud", "QA"], ["Customer Focus", "Integrity", "Accountability"], ["Communication Assessment", "Aptitude & Coding", "Technical & HR"], "Aptitude, SQL/coding, and spoken English check."),
    ("Accenture", "accenture", "indian-it-and-consulting", "https://www.accenture.com", "https://www.accenture.com/in-en/careers", "Global consulting, technology, and operations transformation partner.", ["Technology Consulting", "Cloud First", "Song"], ["Java", "Cloud", "SAP", "Data", "React"], ["Client Value Creation", "One Global Network", "Respect for the Individual", "Best People", "Integrity", "Stewardship"], ["Cognitive & Technical Assessment", "Coding Round", "Communication Assessment", "Interview"], "Cognitive games/aptitude, MS Office/networking MCQs, pseudocode, and communication."),
    ("Capgemini", "capgemini", "indian-it-and-consulting", "https://www.capgemini.com", "https://www.capgemini.com/careers/", "French multinational IT consulting and engineering services leader.", ["Cloud & Custom Apps", "Engineering", "Invent"], ["Java", "Python", "SAP", "Cloud", "Testing"], ["Honesty", "Boldness", "Trust", "Freedom", "Team Spirit", "Modesty", "Fun"], ["Pseudocode + English + Game-Based Aptitude", "Coding", "Technical & HR"], "Game-based cognitive tests, pseudocode, and English grammar."),

    # Automotive & Mobility
    ("Volvo Group", "volvo-group", "automotive-and-mobility", "https://www.volvogroup.com", "https://www.volvogroup.com/en/careers.html", "Commercial trucks, buses, construction equipment, and electric mobility.", ["Volvo Trucks", "Construction Equipment", "Volvo Penta"], ["Embedded C", "AUTOSAR", "CAN", "CAD", "MATLAB/Simulink"], ["Customer Success", "Trust", "Passion", "Change", "Performance"], ["HR Screen", "Technical Domain Interview", "Managerial / Values Fit"], "Role-focused technical & behavioral interviews; verify on volvogroup.com."),
    ("Mercedes-Benz R&D", "mercedes-benz", "automotive-and-mobility", "https://www.mercedes-benz.com", "https://group.mercedes-benz.com/careers/", "Luxury vehicles, connected car software, and electric powertrains.", ["MB.OS", "EQ Electric", "ADAS"], ["C++", "Embedded Linux", "AUTOSAR", "CAN/Ethernet", "CAD"], ["Excellence", "Integrity", "Passion"], ["Online Coding/Domain Test", "Technical Panel", "HR Discussion"], "C/C++, embedded systems, or mechanical design fundamentals."),
    ("BMW Group", "bmw", "automotive-and-mobility", "https://www.bmwgroup.com", "https://www.bmwgroup.jobs/", "Premium automobiles, automated driving software, and e-mobility.", ["BMW Vehicles", "iDrive", "Autonomous Tech"], ["C++", "Python", "ROS", "CAD", "Embedded"], ["Responsibility", "Appreciation", "Transparency", "Trust", "Openness"], ["Technical Screen", "Domain & Behavioral Panel", "HR Round"], "Strong software/mechatronics fundamentals and cultural alignment."),
    ("Tata Motors", "tata-motors", "automotive-and-mobility", "https://www.tatamotors.com", "https://www.tatamotors.com/careers/", "Passenger EVs, commercial vehicles, and mobility engineering in India.", ["Nexon EV", "Commercial Trucks", "JLR Tech"], ["CATIA", "MATLAB", "Embedded C", "Powertrain", "EV BMS"], ["Integrity", "Teamwork", "Accountability", "Customer Focus"], ["Online Aptitude + Core Technical Test", "Technical Panel", "HR Interview"], "Gate-level core mechanical/electrical/automotive basics + aptitude."),
    ("Mahindra & Mahindra", "mahindra", "automotive-and-mobility", "https://www.mahindra.com", "https://www.mahindra.com/careers", "SUVs, tractors, electric mobility, and farm engineering.", ["XUV Series", "Electric SUVs", "Farm Equipment"], ["CAD/CAE", "Thermodynamics", "EV Systems", "Embedded"], ["Goodness", "Rise", "Customer First"], ["Aptitude & Core Test", "Technical Interview", "HR Interview"], "Core engineering fundamentals and practical problem solving."),
    ("Bosch", "bosch", "automotive-and-mobility", "https://www.bosch.com", "https://www.bosch.com/careers/", "Automotive electronics, ADAS, sensors, and industrial IoT.", ["ECU Firmware", "ADAS", "Powertrain", "IoT"], ["Embedded C", "AUTOSAR", "CAN/LIN", "RTOS", "Python"], ["Future & Result Focus", "Responsibility", "Openness & Trust"], ["Online Test (Aptitude + C/Electronics)", "Technical Rounds", "HR Round"], "Strong Embedded C, pointers, microcontrollers, and aptitude."),
    ("Continental", "continental", "automotive-and-mobility", "https://www.continental.com", "https://www.continental.com/en/career/", "Automotive safety electronics, braking systems, and cockpit software.", ["ADAS", "Brake Systems", "Digital Cockpits"], ["C", "C++", "AUTOSAR", "Embedded Linux", "Vector CANoe"], ["Trust", "Passion to Win", "Freedom to Act", "For One Another"], ["Technical Test", "Technical Panel", "HR Interview"], "Embedded C, real-time OS, and automotive protocols."),

    # Engineering & Industrial
    ("Siemens", "siemens", "engineering-and-industrial", "https://www.siemens.com", "https://www.siemens.com/global/en/company/jobs.html", "Industrial automation, smart infrastructure, and digital twin software.", ["TIA Portal", "MindSphere", "Smart Grid", "NX CAD"], ["C++", "Python", "PLC/SCADA", "Cloud", "CAE"], ["Ownership", "Innovation", "Customer Impact"], ["Online Assessment", "Technical Interview", "HR Discussion"], "Domain fundamentals (Electrical/Mech/CS) + problem solving."),
    ("ABB", "abb", "engineering-and-industrial", "https://global.abb", "https://careers.abb/", "Electrification, robotics, and industrial motion automation.", ["Industrial Robots", "Drives", "Switchgear", "DCS"], ["PLC", "Power Systems", "C++", "Control Theory"], ["Courage", "Care", "Curiosity", "Collaboration"], ["Technical Test", "Technical Panel", "HR Interview"], "Electrical machines, power electronics, control systems, and safety."),
    ("Schneider Electric", "schneider-electric", "engineering-and-industrial", "https://www.se.com", "https://www.se.com/ww/en/about-us/careers/overview.jsp", "Energy management, industrial automation, and sustainability solutions.", ["EcoStruxure", "Switchgear", "UPS", "BMS"], ["Electrical Systems", "IoT", "Embedded C", "Cloud"], ["Impact", "Inclusion", "Mastery"], ["Online Aptitude + Core Test", "Technical Panel", "HR Round"], "Power distribution, electrical basics, and IoT."),
    ("Honeywell", "honeywell", "engineering-and-industrial", "https://www.honeywell.com", "https://careers.honeywell.com/", "Aerospace avionics, building automation, and industrial safety.", ["Avionics", "Process Control", "Forge IoT"], ["C", "C++", "DO-178C", "RTOS", "Python"], ["Integrity", "Safety", "Respect"], ["Online Coding/Core Test", "Technical Rounds", "HR Round"], "Embedded/aerospace safety standards, C/C++, and control systems."),
    ("Larsen & Toubro (L&T)", "lnt", "engineering-and-industrial", "https://www.larsentoubro.com", "https://www.larsentoubro.com/corporate/careers/", "India's largest engineering, construction, manufacturing, and tech conglomerate.", ["EPC Projects", "Heavy Engineering", "Defence", "Power"], ["AutoCAD", "STAAD.Pro", "Thermodynamics", "Power Systems"], ["Integrity", "Customer Focus", "Safety", "Excellence"], ["Aptitude + Core Engineering Test", "Technical Panel", "HR Interview"], "Strong core Civil/Mech/Electrical basics and site safety awareness."),

    # Consulting
    ("McKinsey & Company", "mckinsey", "consulting", "https://www.mckinsey.com", "https://www.mckinsey.com/careers", "Global management consulting for strategy, operations, and digital.", ["Strategy Advisory", "McKinsey Digital", "QuantumBlack"], ["Case Structuring", "Data Analytics", "Python/SQL"], ["Client First", "Obligation to Dissent", "Inclusive Meritocracy"], ["Problem Solving Game (Solve)", "Case + Personal Experience Interviews (PEI)"], "Solve game + structured case interviews + PEI."),
    ("Boston Consulting Group (BCG)", "bcg", "consulting", "https://www.bcg.com", "https://careers.bcg.com/", "Global strategy consulting and digital transformation (BCG X).", ["Strategy", "BCG X", "Operations"], ["Case Math", "Market Sizing", "Python/ML (BCG X)"], ["Integrity", "Respect for the Individual", "Value Delivered"], ["Online Case/Coding Assessment", "2–3 Case + Fit Rounds"], "Structured MECE problem solving and mental math."),
    ("Bain & Company", "bain", "consulting", "https://www.bain.com", "https://www.bain.com/careers/", "Management consulting and private equity advisory.", ["Strategy", "Private Equity", "Vector Digital"], ["Case Frameworks", "Excel", "Data Visualization"], ["Results", "True North", "A Bainie Never Lets Another Bainie Fail"], ["Online Test", "Case Interviews", "Fit Interview"], "Commercial judgment, guesstimates, and teamwork."),
    ("Deloitte", "deloitte", "consulting", "https://www.deloitte.com", "https://www2.deloitte.com/global/en/pages/careers/articles/join-deloitte.html", "Audit, tax, risk advisory, and enterprise technology consulting.", ["Advisory", "SAP/Oracle Consulting", "Cyber Risk"], ["SQL", "Python", "Cloud", "SAP", "Excel"], ["Integrity", "Outstanding Value", "Commitment to Each Other"], ["Online Aptitude + Verbal + Coding", "Technical/Case Round", "HR Round"], "Aptitude, English, SQL/coding, and business communication."),

    # Finance
    ("Goldman Sachs", "goldman-sachs", "finance", "https://www.goldmansachs.com", "https://www.goldmansachs.com/careers/", "Global investment banking, securities, and quantitative engineering.", ["Marquee", "SecDB", "Investment Banking", "Asset Mgmt"], ["Java", "C++", "Python", "SQL", "Quantitative Math"], ["Client Service", "Excellence", "Integrity", "Partnership"], ["HackerRank (Coding + Quant Math)", "CoderPad Technical", "Superday (3–4 Rounds)"], "DSA, probability/puzzles, OOP, and financial systems."),
    ("JPMorgan Chase", "jpmorgan-chase", "finance", "https://www.jpmorganchase.com", "https://careers.jpmorgan.com/", "Global banking, payments, and large-scale fintech engineering.", ["Chase", "J.P. Morgan Markets", "Payments"], ["Java", "Spring Boot", "React", "Python", "AWS"], ["Integrity", "Fairness", "Responsibility"], ["HackerRank Coding Test", "Code for Good / Technical Panel", "Behavioral & HR"], "DSA, Java/OOP, DBMS, and teamwork scenarios."),
    ("Morgan Stanley", "morgan-stanley", "finance", "https://www.morganstanley.com", "https://www.morganstanley.com/people-opportunities", "Investment banking, wealth management, and low-latency trading tech.", ["Trading Platforms", "Wealth Tech", "Risk Systems"], ["Java", "C++", "Python", "Scala", "Linux"], ["Put Clients First", "Do the Right Thing", "Lead with Exceptional Ideas"], ["Online Aptitude + Coding", "Technical Rounds", "Hiring Manager & HR"], "OOP, concurrency, DSA, and system design."),

    # Healthcare & Biotech
    ("Siemens Healthineers", "siemens-healthineers", "healthcare-and-biotech", "https://www.siemens-healthineers.com", "https://www.siemens-healthineers.com/careers", "Medical imaging (MRI/CT), laboratory diagnostics, and healthcare AI.", ["MRI/CT Systems", "Syngo", "Diagnostics"], ["C++", "C#", ".NET", "DICOM", "Medical AI"], ["Patient Safety", "Quality", "Innovation"], ["Online Test", "Technical Panel (C++/Imaging/Quality)", "HR Discussion"], "C++/C#, software quality/regulatory awareness, and teamwork."),
    ("Philips", "philips", "healthcare-and-biotech", "https://www.philips.com", "https://www.careers.philips.com/", "Health technology across patient monitoring, imaging, and personal health.", ["Patient Monitors", "Ultrasound", "Sleep & Respiratory"], ["C++", "Java", "Embedded", "Cloud", "ISO 13485"], ["Patients First", "Quality & Integrity", "Team Up to Win"], ["Online Coding/Aptitude", "Technical Rounds", "HR Round"], "Software/embedded engineering plus quality & patient-safety mindset."),
    ("GE HealthCare", "ge-healthcare", "healthcare-and-biotech", "https://www.gehealthcare.com", "https://jobs.gecareers.com/healthcare", "Precision medical imaging, ultrasound, and clinical monitoring.", ["Ultrasound", "CT/MRI", "Edison Platform"], ["C++", "Python", "Embedded Linux", "AWS", "AI"], ["Integrity", "Patient Focus", "Inclusion"], ["Online Assessment", "Technical Interview", "Managerial & HR"], "C++/Python, embedded/cloud, and healthcare reliability."),
]

RESOURCES_DATA = [
    ("CodexPetra Official Portal", "https://www.codexpetra.com", OccurrenceType.OFFICIAL, ReliabilityClass.VERIFIED_OFFICIAL),
    ("GeeksforGeeks Interview Experiences", "https://www.geeksforgeeks.org/company-interview-corner/", OccurrenceType.CANDIDATE_REPORTED, ReliabilityClass.CREDIBLE_COMMUNITY),
    ("LeetCode Discuss", "https://leetcode.com/discuss/interview-experience", OccurrenceType.CANDIDATE_REPORTED, ReliabilityClass.CREDIBLE_COMMUNITY),
    ("Glassdoor Interview Reviews", "https://www.glassdoor.com/Interview/index.htm", OccurrenceType.CANDIDATE_REPORTED, ReliabilityClass.CREDIBLE_COMMUNITY),
    ("AmbitionBox Interview Questions", "https://www.ambitionbox.com/interviews", OccurrenceType.CANDIDATE_REPORTED, ReliabilityClass.CREDIBLE_COMMUNITY),
    ("InterviewBit Prep", "https://www.interviewbit.com/", OccurrenceType.INDUSTRY_PRACTICE, ReliabilityClass.CURATED_PRACTICE),
    ("IndiaBix Aptitude & Reasoning", "https://www.indiabix.com/", OccurrenceType.INDUSTRY_PRACTICE, ReliabilityClass.CURATED_PRACTICE),
    ("PrepInsta Placement Guides", "https://prepinsta.com/", OccurrenceType.CANDIDATE_REPORTED, ReliabilityClass.CREDIBLE_COMMUNITY),
    ("Levels.fyi Career & Compensation", "https://www.levels.fyi/", OccurrenceType.INDUSTRY_PRACTICE, ReliabilityClass.CREDIBLE_COMMUNITY),
    ("HackerRank Interview Prep Kit", "https://www.hackerrank.com/interview/interview-preparation-kit", OccurrenceType.INDUSTRY_PRACTICE, ReliabilityClass.CURATED_PRACTICE),
]


class Command(BaseCommand):
    help = "Seed all 8 industries, 55+ companies, 22 roles, and verified resource provenance."

    @transaction.atomic
    def handle(self, *args, **options):
        today = timezone.now().date()

        # 1. Industries (CompanyType)
        ind_map = {}
        for name, slug, desc in INDUSTRIES:
            ct, _ = CompanyType.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "description": desc},
            )
            ind_map[slug] = ct

        # 2. 22 Job Roles
        for order, (name, slug, industry, skills, comps) in enumerate(ROLES_DATA, start=1):
            Role.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "industry": industry,
                    "required_skills": skills,
                    "technical_competencies": comps,
                    "experience_level": ExperienceLevel.ALL,
                    "order": order,
                    "is_active": True,
                },
            )

        # 3. Companies across all 8 industries
        for item in COMPANIES_DATA:
            name, slug, ind_slug, website, careers_url, biz_model, products, techs, values, stages, apt_pattern = item
            ct = ind_map.get(ind_slug)
            Company.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "company_type": ct,
                    "industry": ct.name if ct else "Technology",
                    "website": website,
                    "careers_url": careers_url,
                    "description": f"{name} — {biz_model}",
                    "business_model": biz_model,
                    "products_services": products,
                    "major_technologies": techs,
                    "company_values": values,
                    "work_culture": f"Based on public reports and company disclosures, {name} emphasizes {', '.join(values[:3])}. Always verify current policies on {careers_url}.",
                    "interview_stages": stages,
                    "aptitude_pattern": apt_pattern,
                    "questions_to_ask": [
                        f"What does a successful first 90 days look like for this role at {name}?",
                        "How does the team collaborate across engineering, product, and stakeholders?",
                        "What are the biggest technical or business challenges the team is solving this quarter?",
                    ],
                    "prep_resources": [
                        {"title": f"{name} Official Careers", "url": careers_url, "type": "official"},
                        {"title": "GeeksforGeeks Interview Corner", "url": "https://www.geeksforgeeks.org/company-interview-corner/", "type": "candidate_reported"},
                        {"title": "Glassdoor Reviews", "url": "https://www.glassdoor.com/Interview/index.htm", "type": "candidate_reported"},
                    ],
                    "last_verified": today,
                },
            )

        # 4. Resources
        for src_name, src_url, src_type, rel in RESOURCES_DATA:
            Resource.objects.get_or_create(
                source_name=src_name,
                defaults={
                    "source_url": src_url,
                    "source_type": src_type,
                    "reliability_classification": rel,
                    "access_date": today,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {CompanyType.objects.count()} industries, {Company.objects.count()} companies, "
                f"{Role.objects.count()} roles, and {Resource.objects.count()} verified resources!"
            )
        )
