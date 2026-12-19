"""Seed Mechanical, Design, Manufacturing, Automotive, Civil & Operations questions."""
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.content.models import DifficultyLevel, InterviewRound, Question
from apps.content.dept_seeder import seed_department_batch

MECH_COS = ["volvo-group", "mercedes-benz", "bmw", "tata-motors", "mahindra", "bosch", "continental", "lnt", "siemens"]
OPS_COS = ["amazon", "flipkart", "swiggy", "volvo-group", "tata-motors", "bosch", "honeywell", "lnt", "siemens"]

ITEMS = [
    # Mechanical & Design
    ("What is the difference between Bending Moment and Shear Force?", "technical-problem-solving", "Strength of Materials", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["perpendicular cut", "rotation tendency", "max moment where shear=0"],
     "• Shear Force: Sum of vertical forces trying to slice a beam across a cut.\n• Bending Moment: Sum of moments trying to bend the beam.\n• Key Rule: Maximum bending moment occurs where shear force crosses zero.",
     "• Practical Use: Helps place material and stiffeners where stress peaks.",
     MECH_COS, ["mechanical-engineer", "design-engineer", "graduate-engineer-trainee"]),

    ("What is the difference between Ductile and Brittle materials with examples?", "technical-problem-solving", "Materials Science", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["plastic deformation warning", "sudden fracture", "steel vs cast iron"],
     "• Ductile (e.g., mild steel, aluminum): Stretches and bends noticeably before breaking—gives clear warning.\n• Brittle (e.g., cast iron, glass): Snaps suddenly with almost no plastic bending.",
     "• Design Choice: Use ductile materials for structures and crash zones so energy is absorbed safely.",
     MECH_COS, ["mechanical-engineer", "design-engineer", "graduate-engineer-trainee"]),

    ("What is Bernoulli's Principle in Fluid Mechanics and give one engineering use?", "technical-problem-solving", "Fluid Mechanics", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["pressure + velocity + height", "Venturi meter", "carburetor/wing"],
     "• Principle: Along a steady streamline, when fluid speed increases, static pressure drops.\n• Uses: Venturi flow meters, aircraft wing lift, and spray nozzles.",
     "• Assumption: Applies to steady, incompressible, inviscid flow.",
     MECH_COS, ["mechanical-engineer", "graduate-engineer-trainee"]),

    ("What is the difference between Conduction, Convection, and Radiation heat transfer?", "technical-problem-solving", "Heat Transfer", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["solid contact", "fluid movement", "electromagnetic waves"],
     "• Conduction: Heat passes through a solid (hot pan handle).\n• Convection: Heat carried by moving liquid or air (car radiator fan).\n• Radiation: Heat travels as waves even through vacuum (sunlight).",
     "• Cooling Design: Combine aluminum conduction fins + forced-air convection for electronics/EVs.",
     MECH_COS, ["mechanical-engineer", "design-engineer", "graduate-engineer-trainee"]),

    ("What is Surface Roughness (Ra) and why does it matter in rotating shafts?", "technical-problem-solving", "Manufacturing & Design", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["micro-peaks", "friction & wear", "fatigue life", "seal leak"],
     "• Meaning: Ra measures average microscopic peaks and valleys left after machining.\n• Why It Matters: Too rough wears out bearings and leaks oil seals; unnecessarily mirror-smooth wastes grinding cost.",
     "• Rule: Specify tight Ra only on mating/sealing surfaces.",
     MECH_COS, ["design-engineer", "mechanical-engineer"]),

    ("What is the difference between Welding, Brazing, and Soldering?", "technical-problem-solving", "Manufacturing", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["base metal melts", "filler >450°C", "filler <450°C"],
     "• Welding: Melts both base metals together for maximum structural strength.\n• Brazing: Melts only filler above 450°C without melting base metals (great for dissimilar metals).\n• Soldering: Melts filler below 450°C (used for electronics PCBs).",
     "• Strength Order: Welding > Brazing > Soldering.",
     MECH_COS, ["mechanical-engineer", "design-engineer", "graduate-engineer-trainee"]),

    ("What is Sheet Metal Bend Allowance and Springback?", "technical-problem-solving", "Design Engineering", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["neutral axis stretch", "K-factor", "elastic recovery"],
     "• Bend Allowance: Extra flat length needed to account for metal stretching around a bend (using K-factor).\n• Springback: Metal tries to bounce back slightly after the punch lifts—so tooling over-bends by a few degrees to hit the exact angle.",
     "• CAD Tip: Match K-factor with your shop floor's actual V-die tooling before releasing flat patterns.",
     MECH_COS, ["design-engineer", "mechanical-engineer"]),

    ("What is Injection Molding Draft Angle and why is it mandatory?", "technical-problem-solving", "Plastic Part Design", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["1–2° taper", "ejection without scratches", "uniform wall thickness"],
     "• Draft Angle: A slight 1–2° taper on vertical walls of a molded plastic part.\n• Why Needed: Without draft, the plastic part scrapes and sticks inside the steel mold during ejection, leaving drag marks or breaking.",
     "• Bonus Rule: Keep wall thickness uniform to avoid sink marks and warping.",
     MECH_COS, ["design-engineer", "mechanical-engineer"]),

    ("What is NVH (Noise, Vibration, Harshness) in Automotive Engineering?", "technical-problem-solving", "Automotive Engineering", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["cabin comfort", "resonance frequency", "damping & isolation"],
     "• Meaning: NVH measures unwanted sound and vibration felt by passengers.\n• Engineering Fix: Shift structural natural frequencies away from engine/road frequencies, add rubber isolators, and tune acoustic damping.",
     "• EV Shift: Without engine noise in EVs, wind and road tire NVH become even more noticeable!",
     ["volvo-group", "mercedes-benz", "bmw", "tata-motors", "mahindra", "bosch"], ["mechanical-engineer", "design-engineer", "research-and-development"]),

    ("What is Poka-Yoke (Mistake-Proofing) in Manufacturing?", "technical-problem-solving", "Quality & Operations", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["impossible to assemble wrong", "asymmetric pins", "zero defects"],
     "• Idea: Designing parts or fixtures so an operator physically cannot assemble them backwards (like a USB-C vs asymmetric SIM tray).\n• Result: Stops human assembly errors before they ever happen, beating post-inspection.",
     "• Example: Adding an offset dowel pin on a bracket so it only fits one way.",
     OPS_COS, ["operations-manager", "design-engineer", "mechanical-engineer", "qa-sdet"]),

    # Operations, Supply Chain & Project Management
    ("What is Kanban and WIP Limit in Operations & Software?", "technical-problem-solving", "Operations & Agile", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["visual board", "pull system", "limit work in progress", "spot bottlenecks"],
     "• Kanban: Visualizes work moving across columns (To Do → Doing → Done).\n• WIP Limit: Caps how many tasks can sit in 'Doing' at once—forcing the team to finish blocked work instead of starting 10 new tasks and finishing none.",
     "• Impact: Shorter lead times and immediate visibility of bottlenecks.",
     OPS_COS + ["atlassian"], ["operations-manager", "project-manager", "product-manager"]),

    ("What is OEE (Overall Equipment Effectiveness) in manufacturing?", "technical-problem-solving", "Operations & Manufacturing", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["Availability × Performance × Quality", "downtime", "throughput"],
     "• Formula: OEE = Availability × Performance × Quality.\n• Meaning: Tracks what percentage of planned manufacturing time is truly productive—separating machine breakdowns, slow cycles, and scrap defects.",
     "• Benchmark: World-class OEE is around 85%.",
     ["tata-motors", "mahindra", "volvo-group", "bosch", "siemens"], ["operations-manager", "mechanical-engineer"]),

    ("What is Just-in-Time (JIT) inventory and what is its biggest risk?", "technical-problem-solving", "Supply Chain & Operations", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["zero excess stock", "lower holding cost", "supplier disruption risk"],
     "• JIT: Receiving parts right when the assembly line needs them—slashing warehouse costs and freeing cash.\n• Risk: Any strike, port delay, or chip shortage halts the entire factory unless dual-sourcing or small safety buffers exist.",
     "• Modern Balance: Lean JIT + strategic safety stock on single-source parts.",
     OPS_COS, ["operations-manager", "consulting", "business-analyst-apm"]),

    ("What is the Iron Triangle (Scope, Time, Cost) in Project Management?", "technical-problem-solving", "Project Management", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["scope time cost trade-off", "quality center", "stakeholder choice"],
     "• Rule: Scope, Time, and Cost are tied together—you cannot cut Time or Cost without either reducing Scope or hurting Quality.\n• Practice: When a deadline moves closer, show the stakeholder clear options (trim scope vs add resources) instead of silently compromising quality.",
     "• Tip: Always protect quality and testing.",
     ["lnt", "accenture", "deloitte", "tcs", "infosys", "siemens"], ["project-manager", "product-manager", "business-analyst-apm"]),

    ("How do you manage a project risk before it becomes a crisis?", "technical-problem-solving", "Project Management", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["risk register", "probability × impact", "mitigation plan", "owner"],
     "• Identify Early: List potential risks (vendor delay, key engineer leave, API dependency) in a simple Risk Register.\n• Prioritize: Score Probability × Impact and assign an owner + backup plan for the top 3 risks.",
     "• Habit: Review top risks weekly in 5 minutes—never wait for a surprise on delivery day.",
     ["lnt", "deloitte", "accenture", "tcs", "honeywell"], ["project-manager", "operations-manager", "consulting"]),
]


class Command(BaseCommand):
    help = "Seed Mechanical, Design, Automotive, Civil & Operations questions."

    @transaction.atomic
    def handle(self, *args, **options):
        created = seed_department_batch(ITEMS)
        self.stdout.write(
            self.style.SUCCESS(f"Mech/Design/Ops batch done: {created} new. Total: {Question.objects.count()}")
        )
