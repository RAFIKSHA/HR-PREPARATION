"""
Seed command to add Classic Analytical & Logical Interview Puzzles
(12 Coins, 3 Pancakes Flip, 3 Coins, Biased Coin, 1000 Bottles, Hourglasses, Camel & Bananas, 5 Pirates, Flipping Cards).
Safe to run multiple times (uses update_or_create by slug).
All answers use crisp bullet points (•) in simple, human-like spoken English across all 6 profiles.
"""
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.content.models import (
    Category,
    Question,
    AnswerVersion,
    ContentStatus,
    AnswerProfile,
)


CLASSIC_PUZZLES = [
    {
        "text": "You have 12 identical coins, and 1 is fake (either heavier or lighter). Using a balance scale only 3 times, how do you find the fake coin and whether it is heavier or lighter?",
        "slug": "classic-12-coins-3-weighings-puzzle",
        "is_featured": True,
        "key_points": [
            "Split into three groups of 4: A, B, and C",
            "Weigh Group A (4) vs Group B (4) first",
            "Track which side went down and swap coins systematically",
        ],
        "why_it_works": "Splitting into 4-4-4 gives 3 possible outcomes per weighing (left heavy, right heavy, balanced). 3 weighings give 3^3 = 27 states, enough to cover all 24 possibilities (12 coins x 2 weights).",
        "common_mistakes": [
            "Splitting 6 vs 6 on the first weighing (loses too much information)",
            "Forgetting to track whether the odd coin is heavier OR lighter",
            "Not using known-good coins in the second and third weighings",
        ],
        "personalization_tips": "Say 'Let us label the coins 1 to 12 and divide them into three groups of 4' right at the start so the interviewer can follow easily.",
        "fresher": (
            "• Step 1 (Split 4-4-4): Divide the 12 coins into three groups of 4: A, B, and C. Weigh A against B.\n"
            "• Case 1 (A = B): All 8 coins in A and B are real, so the fake is in C. Take 3 coins from C and weigh against 3 real coins from A. If balanced, the 4th coin in C is fake (weigh it against a real coin to know heavy/light). If C is heavier or lighter, we know the direction and just weigh 1 vs 1 of those 3 in weighing #3.\n"
            "• Case 2 (A ≠ B, say A is heavier): Label A as H1-H4 (suspect heavy) and B as L1-L4 (suspect light), while C1-C4 are real. For weighing #2, weigh (H1, H2, L1) vs (H3, L2, C1). From that result (equal, left heavy, or right heavy), at most 3 suspects remain with known direction, solved in weighing #3."
        ),
        "simple": (
            "• First Weighing: Put 4 coins on the left and 4 on the right, keeping 4 aside.\n"
            "• If They Balance: The fake is in the 4 coins kept aside. Now we have 8 real coins to compare against, so 2 more weighings easily find it.\n"
            "• If One Side Drops: The fake is in those 8 coins. Swap 3 coins across sides and mix in real coins on the second weighing to narrow it down to 2 or 3 coins, then finish on the third weighing."
        ),
        "technical": (
            "• Information Theory: There are 24 outcomes (12 coins × 2 states: heavy/light). A 3-state balance scale yields 3^3 = 27 outcomes in 3 weighings.\n"
            "• Partitioning: Group into A(4), B(4), C(4) and weigh A vs B.\n"
            "• State Reduction: On imbalance (A > B), construct weighing #2 as (A1, A2, B1) vs (A3, B2, C1_real). Each branch leaves ≤ 3 candidate states, uniquely resolved in weighing #3."
        ),
        "experienced": (
            "• Approach: I treat this as a decision-tree reduction problem—each weighing must divide the remaining possibilities into at most 3 equal buckets.\n"
            "• Execution: Start with 4 vs 4. If equal, isolate the remaining 4 using known-good coins. If unequal, rotate suspects between pans while anchoring with verified real coins.\n"
            "• Verification: Every branch narrows down to at most 3 suspects with a known heavy/light bias, leaving 1 final weighing to pinpoint the exact coin."
        ),
        "professional": (
            "• Framework: I will structure this in three clear steps: initial 4-4-4 split, suspect isolation, and final verification.\n"
            "• Logic: Weighing 4 vs 4 immediately eliminates either 8 coins or 4 coins, and gives us verified reference coins.\n"
            "• Resolution: Using reference coins in weighings 2 and 3 lets us determine both the exact counterfeit coin and whether it is heavier or lighter."
        ),
        "internship": (
            "• Restate: We have 12 coins, 1 fake (heavy or light), and 3 weighings.\n"
            "• Step-by-Step: First weigh 4 vs 4. If equal, the fake is in the leftover 4, which takes 2 weighings using the known good coins. If unequal, say left is heavier, move 1 coin from left to right, 1 off the scale, and bring in a known good coin for weighing 2.\n"
            "• Final Check: That leaves at most 3 suspects, which 1 final weighing resolves."
        ),
    },
    {
        "text": "You need to cook 3 pancakes on a pan that holds only 2 pancakes at a time. Each side takes 1 minute to cook. What is the minimum time to cook all 3 pancakes on both sides?",
        "slug": "classic-3-pancakes-2-minutes-flip-puzzle",
        "is_featured": True,
        "key_points": [
            "Total sides to cook = 6 sides (3 pancakes × 2 sides)",
            "Pan capacity = 2 sides per minute, so theoretical minimum = 3 minutes",
            "Take one pancake out half-cooked at minute 1",
        ],
        "why_it_works": "Most people waste a pan slot in the 3rd minute by finishing 2 pancakes first (taking 4 minutes). By pulling a half-cooked pancake off at minute 1, both pan slots stay busy for all 3 minutes.",
        "common_mistakes": [
            "Saying 4 minutes (cooking P1 & P2 for 2 mins, then P3 alone for 2 mins)",
            "Assuming once a pancake is on the pan, you cannot take it off until both sides are done",
        ],
        "personalization_tips": "Label the pancakes A, B, and C with sides 1 and 2 (A1, A2, B1, B2, C1, C2) when explaining aloud.",
        "fresher": (
            "• Answer: 3 minutes.\n"
            "• Minute 1: Cook side 1 of Pancake A and side 1 of Pancake B.\n"
            "• Minute 2: Flip Pancake A (cook side 2), take Pancake B off half-cooked, and put side 1 of Pancake C on the pan.\n"
            "• Minute 3: Pancake A is done! Put Pancake B back on (side 2) and flip Pancake C (side 2). At minute 3, all 3 pancakes are fully cooked."
        ),
        "simple": (
            "• Minimum Time: It takes only 3 minutes, not 4.\n"
            "• The Trick: Do not leave an empty spot on the pan. At the end of minute 1, take Pancake B out with one side cooked and put Pancake C in.\n"
            "• Last Minute: While Pancake C finishes its second side in minute 3, put Pancake B back in for its second side. Both finish together!"
        ),
        "technical": (
            "• Resource Utilization: 3 pancakes × 2 sides = 6 unit-tasks. With 2 parallel slots (pan capacity), the lower bound is 6 / 2 = 3 minutes.\n"
            "• Pipeline Schedule: Slot utilization must be 100% every minute: Min 1 (A1, B1) → Min 2 (A2, C1) → Min 3 (B2, C2).\n"
            "• Key Insight: Preemption (pausing B after 1 minute) eliminates the idle slot in the final cycle."
        ),
        "experienced": (
            "• Scheduling Principle: This is a classic parallel-processing optimization problem—6 units of work across 2 workers equals 3 minutes minimum.\n"
            "• Execution: Instead of running two items to completion and leaving one worker idle at the end, I preempt Pancake B after 1 minute.\n"
            "• Result: Minute 1 cooks A1+B1, Minute 2 cooks A2+C1, and Minute 3 cooks B2+C2—achieving 100% pan utilization."
        ),
        "professional": (
            "• Direct Answer: All three pancakes can be cooked in 3 minutes.\n"
            "• Method: In minute 1, cook A and B on one side. In minute 2, flip A, set B aside, and start C. In minute 3, finish the second sides of B and C together.\n"
            "• Takeaway: Keeping both pan slots active every minute avoids wasting a full minute on a single pancake."
        ),
        "internship": (
            "• Restate: 3 pancakes, 2 fit on the pan, 1 minute per side.\n"
            "• Step-by-Step: Minute 1: A (side 1) + B (side 1). Minute 2: Flip A (side 2), remove B, add C (side 1). Minute 3: Remove finished A, put B (side 2) + flip C (side 2).\n"
            "• Check: Every pancake got 2 minutes total, and the pan was never half-empty. Total: 3 minutes."
        ),
    },
    {
        "text": "Three fair coins are tossed at the same time. What is the probability of getting at least two heads?",
        "slug": "classic-3-coins-at-least-two-heads-probability",
        "is_featured": True,
        "key_points": [
            "Total possible outcomes = 2^3 = 8",
            "Favorable outcomes (2 or 3 heads): HHT, HTH, THH, HHH = 4",
            "Probability = 4/8 = 1/2 (50%)",
        ],
        "why_it_works": "Listing all 8 outcomes or using symmetry (getting at least 2 heads is exact opposite of getting at least 2 tails) gives 1/2 cleanly without guesswork.",
        "common_mistakes": [
            "Saying 2/3 or 1/4 without counting the sample space",
            "Forgetting that 'at least two heads' includes 3 heads (HHH)",
            "Treating HHT, HTH, and THH as a single outcome",
        ],
        "personalization_tips": "Mention the symmetry shortcut at the end—interviewers love seeing quick sanity checks.",
        "fresher": (
            "• Sample Space: Tossing 3 coins gives 2 × 2 × 2 = 8 total outcomes.\n"
            "• Favorable Outcomes: 'At least two heads' means 2 heads or 3 heads: HHT, HTH, THH, and HHH—that is 4 outcomes.\n"
            "• Final Answer: 4 / 8 = 1/2 (or 50%). Also by symmetry, you either get ≥2 heads or ≥2 tails, so it has to be 50-50."
        ),
        "simple": (
            "• Answer: 50% (or 1/2).\n"
            "• Why: When you flip 3 coins, there are 8 possible combinations. Out of those 8, four have 2 or 3 heads (HHH, HHT, HTH, THH).\n"
            "• Quick Check: You always end up with either more heads or more tails, and since the coins are fair, both are equally likely!"
        ),
        "technical": (
            "• Binomial Distribution: X ~ Binomial(n=3, p=0.5). Total outcomes = 2^3 = 8.\n"
            "• Calculation: P(X ≥ 2) = P(X=2) + P(X=3) = C(3,2)/8 + C(3,3)/8 = 3/8 + 1/8 = 4/8 = 0.5.\n"
            "• Symmetry Proof: Since P(H) = P(T) = 0.5 and n is odd (no ties possible), P(heads > tails) = 0.5."
        ),
        "experienced": (
            "• Answer: 1/2 or 50%.\n"
            "• Quick Proof: With 3 fair coins, a tie between heads and tails is impossible. By symmetry, getting more heads than tails (≥2 heads) happens exactly half the time.\n"
            "• Verification: Counting combinations confirms 4 out of 8 outcomes (HHH, HHT, HTH, THH)."
        ),
        "professional": (
            "• Result: The probability is 1/2, or 50%.\n"
            "• Breakdown: Out of 8 equally likely outcomes, 3 outcomes yield exactly two heads and 1 outcome yields three heads.\n"
            "• Sanity Check: Because 3 is an odd number of coins, either heads or tails must be the majority, making each majority equally probable at 50%."
        ),
        "internship": (
            "• Restate: 3 fair coins tossed, find probability of ≥ 2 heads.\n"
            "• Steps: Total outcomes = 8 (HHH, HHT, HTH, THH, HTT, THT, TTH, TTT). Favorable = HHH, HHT, HTH, THH (4 outcomes).\n"
            "• Answer: 4/8 = 1/2."
        ),
    },
    {
        "text": "You have 3 coins and 1 is fake (either heavier or lighter). What is the minimum number of weighings on a balance scale to identify the fake coin and its weight difference?",
        "slug": "classic-3-coins-one-fake-balance-scale",
        "is_featured": False,
        "key_points": [
            "Minimum weighings = 2",
            "Weigh Coin 1 vs Coin 2 first",
            "Use a verified real coin in weighing #2 to determine heavy or light",
        ],
        "why_it_works": "One weighing only has 3 outcomes, which cannot distinguish 6 possibilities (3 coins × heavy/light). Two weighings give up to 9 outcomes, easily covering all 6.",
        "common_mistakes": [
            "Saying 1 weighing (you might find Coin 3 is fake if 1=2, but you still wouldn't know if Coin 3 is heavier or lighter!)",
            "Comparing Coin 2 vs Coin 3 without using Coin 1 as a reference",
        ],
        "personalization_tips": "Explicitly point out why 1 weighing is not enough—it shows you noticed the 'heavier or lighter' requirement.",
        "fresher": (
            "• Answer: 2 weighings.\n"
            "• Weighing 1: Put Coin 1 vs Coin 2. If they balance, Coin 3 is fake; in Weighing 2, compare Coin 3 against Coin 1 (real) to see if Coin 3 is heavier or lighter.\n"
            "• If 1 ≠ 2 (say 1 is heavier): Coin 3 is definitely real! In Weighing 2, weigh Coin 1 vs Coin 3 (real). If 1 > 3, Coin 1 is fake and heavier. If 1 = 3, Coin 2 is fake and lighter."
        ),
        "simple": (
            "• Minimum Weighings: 2.\n"
            "• Step 1: Weigh Coin 1 against Coin 2. If they are equal, Coin 3 is the fake one, and we use the 2nd weighing to check if it is heavier or lighter.\n"
            "• Step 2: If Coin 1 and Coin 2 are unequal, Coin 3 must be real. Weigh Coin 1 against Coin 3 to immediately know which coin is fake and whether it's heavy or light."
        ),
        "technical": (
            "• Lower Bound: 3 coins × 2 states (heavy/light) = 6 states. Since 3^1 = 3 < 6 and 3^2 = 9 ≥ 6, minimum weighings = 2.\n"
            "• Decision Tree: Weigh C1 vs C2.\n"
            "• Branching: If C1=C2 → weigh C3 vs C1 (reveals C3 heavy/light). If C1>C2 → weigh C1 vs C3 (if C1>C3 then C1 heavy; if C1=C3 then C2 light)."
        ),
        "experienced": (
            "• Answer: 2 weighings.\n"
            "• Logic: Since we don't know if the fake is heavier or lighter, there are 6 possible states—requiring at least 2 weighings.\n"
            "• Process: Weigh Coin 1 vs Coin 2. This always isolates at least one verified real coin, which we use as a baseline in Weighing 2 to solve both identity and direction."
        ),
        "professional": (
            "• Conclusion: Two weighings are both necessary and sufficient.\n"
            "• Execution: Compare Coin 1 and Coin 2 first. An equal result isolates Coin 3; an unequal result confirms Coin 3 is genuine.\n"
            "• Verification: Comparing one suspect against a verified genuine coin in the second weighing resolves both which coin is counterfeit and its weight bias."
        ),
        "internship": (
            "• Restate: 3 coins, 1 fake (heavy or light), find it and its direction.\n"
            "• Step 1: Weigh Coin 1 vs Coin 2.\n"
            "• Step 2: If equal, weigh Coin 3 vs Coin 1 to check heavy/light. If unequal, weigh Coin 1 vs Coin 3 (which we know is real) to pinpoint the fake and its direction. Total: 2 weighings."
        ),
    },
    {
        "text": "You have a biased coin that lands on Heads 70% of the time. How can you use it to make a fair 50-50 decision?",
        "slug": "classic-biased-coin-fair-50-50-flip",
        "is_featured": True,
        "key_points": [
            "Flip the biased coin twice per round",
            "P(HT) = 0.7 × 0.3 = 0.21 and P(TH) = 0.3 × 0.7 = 0.21 (equal!)",
            "Ignore HH and TT and flip again",
        ],
        "why_it_works": "Known as Von Neumann's trick. Even though single flips are biased, the ordered pairs HT and TH always have the exact same probability p(1-p).",
        "common_mistakes": [
            "Saying 'flip it once and adjust the bet'",
            "Trying to count Heads vs Tails over 10 flips (still biased)",
        ],
        "personalization_tips": "Briefly write out 0.7 × 0.3 = 0.21 for both HT and TH—the math makes the answer undeniable.",
        "fresher": (
            "• Approach: Flip the coin twice in a row instead of once.\n"
            "• Equal Probabilities: The chance of Heads then Tails (HT) is 0.7 × 0.3 = 21%. The chance of Tails then Heads (TH) is 0.3 × 0.7 = 21%.\n"
            "• Decision Rule: Assign HT = Option A, TH = Option B. If you get HH or TT, ignore it and flip twice again. Since HT and TH are equally likely, it's a fair 50-50 choice."
        ),
        "simple": (
            "• The Trick: Flip the coin twice.\n"
            "• Why It Works: Getting Heads-then-Tails has the exact same chance as getting Tails-then-Heads (both are 21%).\n"
            "• Rule: Pick one as 'Yes' and the other as 'No'. If both flips match (HH or TT), just discard and try again."
        ),
        "technical": (
            "• Algorithm: Von Neumann's fairness extractor.\n"
            "• Math: For independent flips with P(H) = p, P(HT) = p(1-p) and P(TH) = (1-p)p. Thus P(HT) = P(TH) regardless of p (as long as 0 < p < 1).\n"
            "• Implementation: Loop two flips; return 1 on HT, 0 on TH, and retry on HH or TT."
        ),
        "experienced": (
            "• Solution: Use Von Neumann's two-flip pairing method.\n"
            "• Logic: Pairwise outcomes HT and TH share identical probability p(1-p) = 0.21, completely canceling out the coin's bias.\n"
            "• Edge Case: Discard HH and TT and repeat; the expected number of rounds is 1 / (2 × 0.21) ≈ 2.38 rounds."
        ),
        "professional": (
            "• Method: Flip the coin in pairs.\n"
            "• Reasoning: While single flips favor Heads, the sequential pairs HT and TH occur with identical probability (21% each).\n"
            "• Rule: Map HT and TH to the two choices, and simply re-flip whenever HH or TT occurs."
        ),
        "internship": (
            "• Restate: Make a fair 50-50 choice using a 70% Heads biased coin.\n"
            "• Solution: Flip twice. P(HT) = 0.7 × 0.3 = 0.21, and P(TH) = 0.3 × 0.7 = 0.21.\n"
            "• Action: Use HT for Choice 1, TH for Choice 2, and repeat if you get HH or TT."
        ),
    },
    {
        "text": "You have 1,000 bottles of wine and 1 is poisoned. The poison kills a rat in exactly 24 hours. What is the minimum number of rats needed to find the poisoned bottle in 24 hours?",
        "slug": "classic-1000-wine-bottles-10-rats-puzzle",
        "is_featured": True,
        "key_points": [
            "Answer: 10 rats",
            "Use binary encoding (2^10 = 1024 ≥ 1000)",
            "Each rat represents 1 bit of the bottle number",
        ],
        "why_it_works": "Because you only have 24 hours, you can only run 1 round of testing. Binary representation turns 10 rats into a 10-bit number capable of uniquely identifying 1,024 bottles.",
        "common_mistakes": [
            "Saying 500 or 999 rats",
            "Trying to do multiple sequential rounds (poison takes 24 hours, so there is no time for round 2)",
        ],
        "personalization_tips": "Give a tiny example like Bottle #5 = 0000000101 in binary, meaning Rat 1 and Rat 3 drink from Bottle #5.",
        "fresher": (
            "• Answer: 10 rats.\n"
            "• Steps: Number the bottles from 1 to 1,000 in 10-bit binary (since 2^10 = 1024). Assign each rat to one bit position (Rat 1 to Rat 10).\n"
            "• Verification: Give a drop from bottle N to every rat whose bit is '1' in N's binary number (e.g. Bottle 5 = 0000000101 goes to Rat 1 and Rat 3). After 24 hours, the exact combination of dead rats spells out the poisoned bottle's binary number!"
        ),
        "simple": (
            "• Answer: Just 10 rats.\n"
            "• How: Every rat can either live (0) or die (1) after 24 hours. With 10 rats, there are 2 × 2... (10 times) = 1,024 different live/dead patterns.\n"
            "• Result: Give each bottle a unique pattern of rats to taste it. After 24 hours, see which rats died—that exact pattern points straight to the poisoned bottle."
        ),
        "technical": (
            "• Binary Encoding: With 1 test cycle (t = 24h), each rat yields 1 bit of information (alive=0, dead=1).\n"
            "• Capacity: Need 2^k ≥ 1000 → k = ceil(log2(1000)) = 10 rats (2^10 = 1024).\n"
            "• Decoding: Bottle i gets sampled by rat j iff ((i >> j) & 1) == 1. After 24h, ∑(dead_rat_j × 2^j) gives the exact poisoned bottle index."
        ),
        "experienced": (
            "• Approach: Since we are limited to a single 24-hour batch window, we must encode bottle IDs in parallel using binary bitmasks.\n"
            "• Sizing: 10 rats provide 2^10 = 1,024 unique bit combinations, comfortably covering 1,000 bottles.\n"
            "• Readout: Map each bottle ID (1–1000) to binary; each rat drinks from bottles where its bit is 1. Reading the dead rats as 1s and live rats as 0s directly decodes the poisoned bottle."
        ),
        "professional": (
            "• Direct Answer: Only 10 rats are required.\n"
            "• Method: Assign each bottle a unique 10-bit binary code from 1 to 1,000, and assign one rat per bit.\n"
            "• Outcome: After 24 hours, the pattern of surviving and non-surviving rats forms the exact binary number of the poisoned bottle."
        ),
        "internship": (
            "• Restate: 1,000 bottles, 1 poisoned, 24 hours to test.\n"
            "• Think Aloud: We only get one round, so we use binary. 2^9 = 512 (too small), 2^10 = 1024 (enough).\n"
            "• Solution: Label bottles in binary, feed drops to rats matching the '1' bits, and read the dead rats in binary after 24 hours. Answer: 10 rats."
        ),
    },
    {
        "text": "You have a 4-minute hourglass and a 7-minute hourglass. How do you measure exactly 9 minutes?",
        "slug": "classic-4-min-7-min-hourglass-9-minutes",
        "is_featured": False,
        "key_points": [
            "Start both hourglasses at 0 minutes",
            "Track when each runs out and flip immediately",
            "Use the 1-minute leftover in the 7-minute glass at minute 8",
        ],
        "why_it_works": "Classic state-tracking puzzle. Flipping the hourglasses immediately as they empty lets you trap a 1-minute remainder, turning 8 + 1 into 9 minutes.",
        "common_mistakes": [
            "Trying to measure 9 minutes starting from minute 0 without overlapping flips",
            "Losing track of how much sand is left in the other hourglass during a flip",
        ],
        "personalization_tips": "State the timestamp (Min 0, Min 4, Min 7, Min 8, Min 9) on every line so the interviewer sees exact timing.",
        "fresher": (
            "• Min 0: Start both the 4-min and 7-min hourglasses together.\n"
            "• Min 4: The 4-min glass runs out—flip it immediately (7-min has 3 mins left).\n"
            "• Min 7: The 7-min glass runs out—flip it immediately (4-min has 1 min left).\n"
            "• Min 8: The 4-min glass runs out! At this moment, the 7-min glass has run for 1 minute. Flip the 7-min glass back over—its 1 minute of sand runs out at Min 9!"
        ),
        "simple": (
            "• Start Together: Turn both the 4-minute and 7-minute glasses over at the same time.\n"
            "• Keep Flipping: Flip the 4-minute glass at minute 4, and flip the 7-minute glass at minute 7.\n"
            "• Catch 1 Minute: At minute 8, the 4-minute glass finishes, leaving 1 minute of sand on the bottom of the 7-minute glass. Flip the 7-minute glass back right then—it finishes at minute 9!"
        ),
        "technical": (
            "• State Transitions (Time, 4m_rem, 7m_rem):\n"
            "• t=0: (4, 7) → t=4: (0→4, 3) → t=7: (1, 0→7) → t=8: (0, 6_top / 1_bottom).\n"
            "• Final Flip at t=8: Invert the 7-min glass so the 1-min bottom sand drains, terminating at t = 8 + 1 = 9 minutes."
        ),
        "experienced": (
            "• Strategy: Run both timers in parallel and capture a 1-minute offset.\n"
            "• Steps: Flip 4m and 7m at t=0. Flip 4m at t=4. Flip 7m at t=7. At t=8, 4m empties, meaning 7m has drained for exactly 1 minute.\n"
            "• Completion: Invert 7m at t=8 to measure that final 1 minute, hitting exactly 9 minutes."
        ),
        "professional": (
            "• Direct Solution: Start both hourglasses at 0 minutes.\n"
            "• Timeline: Flip the 4-minute glass at 4 minutes, and flip the 7-minute glass at 7 minutes. At minute 8, when the 4-minute glass empties, flip the 7-minute glass back over.\n"
            "• Verification: Since it had only run for 1 minute since minute 7, flipping it measures 1 final minute—reaching 9 minutes."
        ),
        "internship": (
            "• Restate: Measure 9 minutes using 4-min and 7-min hourglasses.\n"
            "• Steps: Flip both at t=0. At t=4, flip 4m. At t=7, flip 7m. At t=8, 4m ends (7m has 1 min in bottom). Flip 7m right at t=8.\n"
            "• Check: 8 + 1 = 9 minutes."
        ),
    },
    {
        "text": "A camel must carry 3,000 bananas across a 1,000 km desert. It can carry at most 1,000 bananas and eats 1 banana per km. What is the maximum number of bananas that can reach the other side?",
        "slug": "classic-camel-3000-bananas-1000-km-puzzle",
        "is_featured": False,
        "key_points": [
            "Move in stages using drop-off checkpoints",
            "Checkpoint 1 at 200 km (5 trips cost 5 bananas/km → leaves 2,000)",
            "Checkpoint 2 at 533 km (3 trips cost 3 bananas/km → leaves 1,000)",
            "Final Answer: 533 bananas",
        ],
        "why_it_works": "If the camel tries to walk 1,000 km straight, it eats all 1,000 bananas and arrives with 0. Dropping intermediate caches minimizes round-trip burn rate as the total pile shrinks.",
        "common_mistakes": [
            "Saying 0 bananas (assuming no intermediate drop-offs are allowed)",
            "Forgetting that the camel also eats 1 banana/km on the return trips",
        ],
        "personalization_tips": "Explain why the burn rate drops from 5 bananas/km to 3 bananas/km to 1 banana/km as the number of loads decreases.",
        "fresher": (
            "• Answer: 533 bananas.\n"
            "• Stage 1 (0 → 200 km): With 3,000 bananas (3 loads), the camel needs 5 trips per km (3 forward, 2 back), eating 5/km. Over 200 km it eats 1,000 bananas, leaving 2,000 at km 200.\n"
            "• Stage 2 (200 → 533 km): With 2,000 bananas (2 loads), it needs 3 trips per km (2 forward, 1 back), eating 3/km. Over 333 km it eats 999 bananas, leaving ~1,001 at km 533 (take 1,000).\n"
            "• Stage 3 (533 → 1,000 km): Carry 1,000 bananas for the remaining 467 km (1 trip, 1/km) → 1,000 - 467 = 533 bananas delivered!"
        ),
        "simple": (
            "• Answer: 533 bananas.\n"
            "• How: The camel cannot carry all 3,000 at once, so it drops piles along the way.\n"
            "• Breakdown: First it moves 2,000 bananas to the 200 km mark (eating 1,000 on back-and-forth trips). Then it moves 1,000 bananas to the 533 km mark. Finally, it walks the last 467 km with 1,000 bananas and delivers 533."
        ),
        "technical": (
            "• Optimization: Minimize fuel cost per km by reducing pile count to multiples of max capacity (1,000).\n"
            "• Step 1: 3,000 → 2,000 takes 1,000 / 5 = 200 km.\n"
            "• Step 2: 2,000 → 1,000 takes 1,000 / 3 = 333.33 km (use 333 km, leaving 1,001 → carry 1,000).\n"
            "• Step 3: Remaining distance = 1,000 - 533 = 467 km. Delivered = 1,000 - 467 = 533."
        ),
        "experienced": (
            "• Principle: This is a multi-stage transport optimization problem where round-trip overhead scales with batch count.\n"
            "• Milestones: Drop from 3 batches to 2 batches at 200 km (5/km burn), and from 2 batches to 1 batch at 533 km (3/km burn).\n"
            "• Final Leg: With 1,000 bananas for the final 467 km, 533 bananas survive the journey."
        ),
        "professional": (
            "• Result: A maximum of 533 bananas can be delivered.\n"
            "• Strategy: Establish two intermediate supply depots—first at 200 km to reduce the stock to 2,000, and second at 533 km to reduce it to 1,000.\n"
            "• Outcome: On the final 467 km single-trip leg, 533 bananas remain."
        ),
        "internship": (
            "• Restate: 3,000 bananas, 1,000 km, max carry 1,000, eats 1/km.\n"
            "• Steps: Stage 1: 5 trips/km for 200 km → 2,000 left at 200 km. Stage 2: 3 trips/km for 333 km → 1,000 left at 533 km. Stage 3: 1 trip/km for 467 km → 533 left.\n"
            "• Answer: 533 bananas."
        ),
    },
    {
        "text": "Five smart pirates must split 100 gold coins. The senior pirate proposes a split; if at least 50% (including himself) agree, it passes, otherwise he is thrown overboard. How does he keep the most coins?",
        "slug": "classic-5-pirates-100-gold-coins-puzzle",
        "is_featured": False,
        "key_points": [
            "Work backwards from 2 pirates (P4, P5)",
            "P1 only needs 2 other votes (3 out of 5 = ≥50%)",
            "Optimal Split: 98, 0, 1, 0, 1",
        ],
        "why_it_works": "Backward induction (game theory) lets you calculate exact minimum bribes needed to secure 50% votes because every pirate is rational and greedy.",
        "common_mistakes": [
            "Giving coins to Pirate 2 or Pirate 4 (they are too expensive to bribe)",
            "Assuming Pirate 1 must split evenly like 20 each",
        ],
        "personalization_tips": "Start from 'Suppose only 2 pirates are left'—solving from the end makes the logic crystal clear.",
        "fresher": (
            "• Answer: P1 keeps 98 coins and gives 1 coin each to P3 and P5 (Split: 98, 0, 1, 0, 1).\n"
            "• Work Backwards: With 2 pirates (P4, P5), P4 proposes (100, 0) and passes with his own 50% vote. With 3 pirates (P3, P4, P5), P3 offers (99, 0, 1)—P5 takes 1 coin since he gets 0 if P3 dies.\n"
            "• At 5 Pirates: P2 would propose (99, 0, 1, 0) if P1 dies. So P1 bribes P3 and P5 with 1 coin each (better than the 0 they'd get under P2), securing 3/5 votes and keeping 98 coins!"
        ),
        "simple": (
            "• Answer: Pirate 1 keeps 98 coins, and gives 1 coin to Pirate 3 and 1 coin to Pirate 5.\n"
            "• Why: If Pirate 1 dies, Pirate 2 takes over and gives 0 coins to Pirates 3 and 5.\n"
            "• Smart Deal: So Pirates 3 and 5 gladly accept just 1 coin from Pirate 1 instead of getting 0 later. That gives Pirate 1 three votes (himself + 3 + 5), so the plan passes!"
        ),
        "technical": (
            "• Game Theory (Backward Induction): Let P5 be most junior, P1 most senior.\n"
            "• Base Cases: 2 pirates → (100, 0). 3 pirates → (99, 0, 1). 4 pirates → (99, 0, 1, 0) [P2 needs 1 vote, bribes P4].\n"
            "• 5-Pirate Equilibrium: P1 needs 2 votes. Bribing P3 (gets 0 under P2) and P5 (gets 0 under P2) with 1 coin each yields (98, 0, 1, 0, 1)."
        ),
        "experienced": (
            "• Method: Backward induction from the 2-player base case.\n"
            "• Analysis: P1 needs 2 additional votes (3/5 ≥ 50%). Under P2's 4-pirate proposal (99, 0, 1, 0), P3 and P5 receive nothing.\n"
            "• Optimal Offer: P1 offers 1 coin each to P3 and P5, giving them strictly more than their fallback (0), locking in 98 coins for himself."
        ),
        "professional": (
            "• Optimal Proposal: 98 for Pirate 1, 0 for Pirate 2, 1 for Pirate 3, 0 for Pirate 4, and 1 for Pirate 5.\n"
            "• Rationale: By analyzing what happens if Pirate 1 is eliminated, Pirate 3 and Pirate 5 both face receiving zero coins under Pirate 2.\n"
            "• Result: Offering 1 coin each secures their rational votes, giving Pirate 1 a 3-to-2 majority."
        ),
        "internship": (
            "• Restate: 5 pirates, 100 coins, need ≥50% vote.\n"
            "• Backwards Check: 2 pirates: (100,0). 3 pirates: (99,0,1). 4 pirates: (99,0,1,0).\n"
            "• 5 Pirates: P1 needs 2 votes, so he gives 1 coin each to P3 and P5 (who get 0 if P1 dies). Split: 98, 0, 1, 0, 1."
        ),
    },
    {
        "text": "In a dark room, you have a deck of 52 cards with 10 cards facing up and 42 facing down. How do you split the deck into two piles with the exact same number of face-up cards?",
        "slug": "classic-blindfolded-deck-flip-cards-puzzle",
        "is_featured": False,
        "key_points": [
            "Make one pile of 10 cards and one pile of 42 cards",
            "Flip every card in the 10-card pile upside down",
            "Both piles end up with (10 - k) face-up cards",
        ],
        "why_it_works": "Same mathematical principle as the 100 coins puzzle—taking a pile equal to the total face-up count (10) and flipping it converts face-down cards into face-up cards.",
        "common_mistakes": [
            "Splitting the deck 26 and 26",
            "Trying to feel the ink or edge of the cards",
        ],
        "personalization_tips": "Plug in a quick example like k = 3 face-up cards in the small pile to prove both piles end up with 7.",
        "fresher": (
            "• Step 1: Count out 10 cards into Pile A, and leave the remaining 42 cards in Pile B.\n"
            "• Step 2: Flip all 10 cards in Pile A upside down.\n"
            "• Proof: Suppose Pile A originally had 'k' face-up cards. Then Pile B has (10 - k) face-up cards. When you flip all 10 cards in Pile A, its (10 - k) face-down cards turn face-up—so both piles now have (10 - k) face-up cards!"
        ),
        "simple": (
            "• Easy Trick: Take any 10 cards to make a small pile, and leave the other 42 in a big pile.\n"
            "• Flip Step: Flip all 10 cards in the small pile upside down.\n"
            "• Why It Works: If 3 face-up cards were in your small pile, then 7 were in the big pile. Flipping the 10 cards turns the other 7 cards face-up—so both piles have 7!"
        ),
        "technical": (
            "• Algebraic Proof: Let k be the face-up cards in a randomly chosen subset A of size 10 (0 ≤ k ≤ 10).\n"
            "• Complement: Pile B (size 42) contains 10 - k face-up cards.\n"
            "• Inversion: Flipping all cards in A turns its k face-up cards face-down and its (10 - k) face-down cards face-up, matching Pile B."
        ),
        "experienced": (
            "• Solution: Partition into a 10-card pile and a 42-card pile, then invert the 10-card pile.\n"
            "• Verification: Regardless of how many face-up cards (k) land in the 10-card pile, the remaining 42 cards hold (10 - k) face-up cards. Inverting the 10-card pile turns its (10 - k) face-down cards face-up, guaranteeing equality."
        ),
        "professional": (
            "• Direct Method: Separate any 10 cards into a second pile and flip all 10 of those cards over.\n"
            "• Logic: The number of face-down cards in the 10-card pile automatically equals the number of face-up cards left in the 42-card pile.\n"
            "• Outcome: Flipping the 10-card pile equalizes the face-up count in both piles."
        ),
        "internship": (
            "• Restate: 52 cards, 10 face-up, blindfolded, make two piles with equal face-up cards.\n"
            "• Steps: Pick 10 cards as Pile 1, leave 42 in Pile 2, and flip all 10 cards in Pile 1.\n"
            "• Check: If k=4 were face-up in Pile 1, Pile 2 has 6. Flipping Pile 1 makes its 6 face-down cards face-up. Both have 6!"
        ),
    },
]


class Command(BaseCommand):
    help = "Seed 9 classic analytical & logical interview puzzles (12 coins, 3 pancakes, 3 coins, etc.) across all 6 profiles."

    @transaction.atomic
    def handle(self, *args, **options):
        cat, _ = Category.objects.get_or_create(
            slug="puzzles-analytical-riddles",
            defaults={
                "name": "Puzzles & Analytical Riddles",
                "description": "Classic logical, mathematical, and lateral-thinking puzzles asked in IT & tech interviews.",
                "order": 9,
            },
        )

        created_count = 0
        updated_count = 0

        for item in CLASSIC_PUZZLES:
            question, created = Question.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "text": item["text"],
                    "category": cat,
                    "company": None,  # Common question across all companies
                    "role": None,
                    "is_star_method": False,
                    "is_featured": item.get("is_featured", False),
                    "status": ContentStatus.PUBLISHED,
                },
            )
            if created:
                created_count += 1
            else:
                updated_count += 1

            for profile_enum in AnswerProfile:
                profile_key = profile_enum.value
                AnswerVersion.objects.update_or_create(
                    question=question,
                    profile=profile_key,
                    defaults={
                        "sample_response": item[profile_key],
                        "key_points": item["key_points"],
                        "why_it_works": item["why_it_works"],
                        "common_mistakes": item["common_mistakes"],
                        "personalization_tips": item["personalization_tips"],
                        "status": ContentStatus.PUBLISHED,
                    },
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Classic puzzles seeded! Created: {created_count}, Updated: {updated_count}. Total puzzles in DB: {Question.objects.filter(category=cat).count()}"
            )
        )
