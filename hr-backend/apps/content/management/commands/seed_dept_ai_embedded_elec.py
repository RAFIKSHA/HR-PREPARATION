"""Seed AI/ML/Data Science, Embedded/VLSI, and Electrical/Power questions."""
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.content.models import DifficultyLevel, InterviewRound, Question
from apps.content.dept_seeder import seed_department_batch

AI_COS = ["google", "meta", "microsoft", "amazon", "nvidia", "databricks", "snowflake", "flipkart", "swiggy"]
EMB_COS = ["bosch", "continental", "qualcomm", "nvidia", "intel", "amd", "volvo-group", "mercedes-benz", "tata-motors"]
ELEC_COS = ["abb", "schneider-electric", "siemens", "honeywell", "lnt", "tata-motors", "mahindra"]

ITEMS = [
    # AI / ML / Data Science
    ("What is Gradient Descent and what does the Learning Rate do?", "technical-problem-solving", "AI & Machine Learning", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["loss minimum", "step size", "overshoot vs slow"],
     "• Idea: Gradient Descent adjusts model weights step-by-step downhill to minimize prediction error (loss).\n• Learning Rate: Controls step size—too high overshoots the minimum; too low makes training crawl.",
     "• Optimizer: Adam adapts learning rates per parameter for faster, smoother convergence.",
     AI_COS, ["ml-engineer", "data-scientist"]),

    ("What is the difference between L1 (Lasso) and L2 (Ridge) Regularization?", "technical-problem-solving", "AI & Machine Learning", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["penalty term", "sparse zeros (L1)", "shrink weights (L2)"],
     "• Goal: Both add a penalty on large weights to stop overfitting.\n• L1 (Lasso): Adds |w| penalty—can push weak feature weights all the way to zero (automatic feature selection).\n• L2 (Ridge): Adds w² penalty—shrinks weights smoothly toward zero without deleting features.",
     "• Choice: Use L1 when you want a simpler model with fewer features; L2 when all features contribute.",
     AI_COS, ["ml-engineer", "data-scientist"]),

    ("What is Random Forest vs XGBoost (Gradient Boosting)?", "technical-problem-solving", "AI & Machine Learning", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["bagging parallel", "boosting sequential", "tabular data"],
     "• Random Forest (Bagging): Builds many independent trees on random subsets and averages them—great at reducing variance and hard to overfit.\n• XGBoost (Boosting): Builds trees sequentially where each new tree fixes the mistakes of the previous ones—usually wins tabular competitions.",
     "• Trade-off: XGBoost is more accurate on tabular data, while Random Forest needs less hyperparameter tuning.",
     AI_COS, ["ml-engineer", "data-scientist", "data-analyst"]),

    ("What is Confusion Matrix and Accuracy Paradox on imbalanced data?", "technical-problem-solving", "AI & Machine Learning", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["TP FP TN FN", "99% fraud trap", "PR-AUC / F1"],
     "• Problem: If 99% of transactions are normal and 1% are fraud, a dumb model that always predicts 'Normal' gets 99% accuracy while catching 0% fraud!\n• Fix: Check the Confusion Matrix (TP, FP, TN, FN) and evaluate Precision, Recall, F1, or PR-AUC instead of raw accuracy.",
     "• Handling Imbalance: Use class weights, threshold tuning, or SMOTE carefully on training folds only.",
     AI_COS + ["paypal", "stripe", "visa"], ["ml-engineer", "data-scientist", "data-analyst"]),

    ("What is Feature Scaling (Standardization vs Normalization) and which models need it?", "technical-problem-solving", "AI & Machine Learning", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["distance-based models", "0-1 vs mean 0", "trees don't need it"],
     "• Why Scale: Distance-based models (KNN, SVM, K-Means, Linear/Neural Nets) get biased if salary is 100,000 and age is 25.\n• Standardization (Z-score): Centers around mean 0, std 1 (handles outliers better).\n• Note: Tree models (Random Forest, XGBoost) do NOT need feature scaling.",
     "• Rule: Fit the scaler on train data only, then transform validation/test.",
     AI_COS, ["ml-engineer", "data-scientist"]),

    ("What is Data Drift vs Concept Drift in production ML?", "technical-problem-solving", "MLOps & Production AI", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["input distribution shift", "relationship change", "retraining"],
     "• Data Drift: Input features change (e.g., inflation shifts average order amounts upward).\n• Concept Drift: The relationship between input and target changes (e.g., remote work changed what makes a customer buy laptops).\n• Action: Monitor input distributions and live prediction accuracy, and trigger scheduled or metric-based retraining.",
     "• MLOps Must: Always log predictions and ground truth feedback.",
     AI_COS, ["ml-engineer", "data-scientist"]),

    ("What is Attention / Self-Attention in Transformer LLMs (simple intuition)?", "technical-problem-solving", "AI & Deep Learning", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["context weights", "Query Key Value", "parallel tokens"],
     "• Intuition: When reading 'The bank by the river was steep', Self-Attention lets the word 'bank' look at 'river' so it knows it means a riverbank, not a money bank.\n• Benefit: Unlike older RNNs, Transformers process all words in parallel and capture long-range context cleanly.",
     "• Keep It Simple: Focus on dynamic context weighting rather than heavy matrix math unless asked.",
     ["google", "meta", "microsoft", "nvidia", "databricks"], ["ml-engineer", "data-scientist", "research-and-development"]),

    ("What is ROC-AUC and what does AUC = 0.5 vs 1.0 mean?", "technical-problem-solving", "AI & Machine Learning", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["ranking quality", "TPR vs FPR", "random guess 0.5"],
     "• Meaning: ROC-AUC measures how well a classifier ranks positive examples above negative ones across all thresholds.\n• Scale: 0.5 = random coin flip; 1.0 = perfect separation.",
     "• Caveat: On extreme class imbalance (like 0.1% fraud), PR-AUC is more informative than ROC-AUC.",
     AI_COS, ["ml-engineer", "data-scientist"]),

    # Embedded Systems & VLSI
    ("What is DMA (Direct Memory Access) and why does it speed up microcontrollers?", "technical-problem-solving", "Embedded Systems", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["bypass CPU", "peripheral to RAM", "low CPU load"],
     "• Idea: Normally the CPU copies every byte from an ADC or UART to RAM.\n• DMA: A dedicated hardware controller transfers blocks directly between peripherals and RAM without waking the CPU—freeing the CPU for real math or sleep mode.",
     "• Caution: Watch cache coherency on Cortex-M7/MPU systems when sharing DMA buffers.",
     EMB_COS, ["embedded-engineer", "electrical-engineer", "research-and-development"]),

    ("What is the difference between Polling and Interrupt-Driven I/O?", "technical-problem-solving", "Embedded Systems", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["busy-wait loop", "event-driven", "power saving"],
     "• Polling: CPU keeps checking a status flag in a loop—wastes CPU cycles and battery.\n• Interrupt-Driven: CPU sleeps or does other work, and hardware triggers an ISR only when data actually arrives.",
     "• Hybrid: For ultra-high-rate interfaces, combine DMA with a half-full/full interrupt.",
     EMB_COS, ["embedded-engineer", "electrical-engineer"]),

    ("What is Little-Endian vs Big-Endian byte ordering?", "technical-problem-solving", "Embedded & Systems", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["LSB first", "MSB first", "network byte order"],
     "• Little-Endian (x86, most ARM): Stores the least significant byte at the lowest memory address.\n• Big-Endian (Network TCP/IP): Stores the most significant byte first.\n• Why It Matters: Always use htons()/ntohl() when sending multi-byte integers over a network or CAN bus.",
     "• Quick Test: Cast a 32-bit int 0x01020304 to a char* and check byte[0].",
     EMB_COS, ["embedded-engineer", "sde-backend"]),

    ("What is Pull-Up vs Pull-Down resistor on GPIO pins?", "technical-problem-solving", "Embedded & Electronics", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["avoid floating pin", "default HIGH or LOW", "open-drain I2C"],
     "• Problem: An unconnected input pin floats randomly between 0 and 1 from electrical noise.\n• Fix: A pull-up resistor gently holds the pin HIGH (3.3V/5V) until a button pulls it to Ground; a pull-down holds it LOW until driven HIGH.",
     "• Bonus: I2C lines require pull-up resistors because devices only pull the line LOW (open-drain).",
     EMB_COS, ["embedded-engineer", "electrical-engineer", "graduate-engineer-trainee"]),

    ("What is Priority Inversion in RTOS and how does Priority Inheritance fix it?", "technical-problem-solving", "Embedded RTOS", InterviewRound.TECHNICAL, DifficultyLevel.HARD,
     ["shared mutex", "medium task preempts low", "Mars Pathfinder"],
     "• Problem: A low-priority task holds a mutex needed by a high-priority task, while a medium-priority task keeps preempting the low one—stalling the high-priority task!\n• Fix: Priority Inheritance temporarily boosts the low task's priority to match the waiting high task until it releases the mutex.",
     "• Famous Example: The Mars Pathfinder watchdog reset bug was caused by priority inversion.",
     EMB_COS, ["embedded-engineer", "research-and-development"]),

    ("What is Memory-Mapped I/O vs Port-Mapped I/O?", "technical-problem-solving", "Embedded Architecture", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["shared address space", "ARM pointers", "x86 IN/OUT"],
     "• Memory-Mapped (ARM, RISC-V): Hardware registers sit at regular memory addresses, so C code reads/writes them using volatile pointers.\n• Port-Mapped (x86): Uses a separate I/O address space with special IN/OUT CPU instructions.",
     "• Embedded Tip: Always access memory-mapped peripheral registers via volatile pointers.",
     EMB_COS, ["embedded-engineer"]),

    ("What is ADC Resolution and Sampling Rate (Nyquist Theorem)?", "technical-problem-solving", "Electronics & Embedded", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["bits per step", "2× max frequency", "aliasing"],
     "• Resolution: Number of bits (e.g., 12-bit ADC = 4,096 discrete steps across 3.3V).\n• Nyquist Theorem: You must sample at least 2× the highest signal frequency (usually 5–10× in practice) to avoid aliasing distortion.",
     "• Hardware Tip: Add a simple RC low-pass anti-aliasing filter before the ADC pin.",
     EMB_COS, ["embedded-engineer", "electrical-engineer"]),

    # Electrical & Power Systems
    ("What is the difference between a Step-Up and Step-Down (Buck/Boost) DC-DC converter vs Linear Regulator (LDO)?", "technical-problem-solving", "Power Electronics", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["efficiency", "switching inductor", "heat loss in LDO"],
     "• Linear Regulator (LDO): Cheap and ultra-low-noise, but drops excess voltage as heat—inefficient when Vin >> Vout.\n• Switching Buck/Boost: Uses high-frequency MOSFET switching + inductor to step voltage down/up at 85–95% efficiency.",
     "• Choice: Buck for battery efficiency; LDO after a Buck when powering sensitive analog/RF sensors.",
     ELEC_COS + EMB_COS, ["electrical-engineer", "embedded-engineer"]),

    ("What is Harmonics in power systems and why are they harmful?", "technical-problem-solving", "Electrical Engineering", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["non-linear loads", "VFDs/SMPS", "overheating", "harmonic filters"],
     "• Cause: Non-linear loads (VFDs, rectifiers, LEDs) draw distorted current at multiples of 50/60 Hz (3rd, 5th, 7th harmonics).\n• Harm: Overheats transformers and neutral wires, trips breakers, and interferes with sensitive electronics.\n• Fix: Use passive/active harmonic filters or 12-pulse drives.",
     "• Standard: Mention IEEE 519 harmonic limits.",
     ELEC_COS, ["electrical-engineer", "operations-manager"]),

    ("What is the difference between Fuse, Relay, and Circuit Breaker?", "technical-problem-solving", "Electrical Engineering", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["one-time melt", "detect fault", "resettable switch"],
     "• Fuse: Melts a metal wire once on overcurrent—cheap and fast, must be replaced.\n• Relay: Detects a fault (overvoltage, earth fault) and sends a trip signal.\n• Circuit Breaker: Mechanical switch that opens safely under fault current and can be reset.",
     "• High Voltage: Relays sense, Circuit Breakers interrupt!",
     ELEC_COS, ["electrical-engineer", "graduate-engineer-trainee"]),

    ("What is Regenerative Energy & Dynamic Braking in Industrial Drives (VFDs)?", "technical-problem-solving", "Electrical & Drives", InterviewRound.TECHNICAL, DifficultyLevel.MEDIUM,
     ["overhauling load", "DC bus rise", "braking resistor"],
     "• Problem: When a crane lowers a load or a heavy flywheel brakes, the motor acts as a generator pushing energy back into the VFD's DC bus, raising voltage.\n• Fix: Either burn excess energy safely in a Dynamic Braking Resistor, or feed it back to the grid using a Regenerative Drive.",
     "• Use Case: Elevators, cranes, and EVs.",
     ELEC_COS, ["electrical-engineer", "operations-manager"]),

    ("What is SCADA and how does it work with PLCs?", "technical-problem-solving", "Industrial Automation", InterviewRound.TECHNICAL, DifficultyLevel.EASY,
     ["supervisory dashboard", "alarms & logging", "PLC executes control"],
     "• PLC: Runs real-time local machine control on the shop floor.\n• SCADA: Sits above multiple PLCs to give operators a live plant-wide screen, alarm history, trends, and remote setpoints.",
     "• Clear Split: PLCs control machines; SCADA monitors and supervises the whole plant.",
     ELEC_COS, ["electrical-engineer", "operations-manager", "graduate-engineer-trainee"]),
]


class Command(BaseCommand):
    help = "Seed AI/ML, Embedded/VLSI, and Electrical questions."

    @transaction.atomic
    def handle(self, *args, **options):
        created = seed_department_batch(ITEMS)
        self.stdout.write(
            self.style.SUCCESS(f"AI/Embedded/Electrical batch done: {created} new. Total: {Question.objects.count()}")
        )
