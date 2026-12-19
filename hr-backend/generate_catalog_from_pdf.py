import json
import re
import pymupdf

PDF_PATH = r"C:\Users\brahm\.gemini\antigravity\brain\3a264b2f-5e92-4cb0-b8bc-6dd60a7c7697\.user_uploaded\media_1794462909335_b147b40e.pdf"
OUT_JSON = r"D:\codexpetra-hr\hr-backend\company_data\official_240_catalog.json"

COMPANY_MAP = {
    "TCS": {"slug": "tcs", "name": "Tata Consultancy Services (TCS)"},
    "INF": {"slug": "infosys", "name": "Infosys"},
    "WIP": {"slug": "wipro", "name": "Wipro"},
    "HCL": {"slug": "hcltech", "name": "HCLTech"},
    "COG": {"slug": "cognizant", "name": "Cognizant"},
    "ACC": {"slug": "accenture", "name": "Accenture"},
    "CAP": {"slug": "capgemini", "name": "Capgemini"},
    "TEC": {"slug": "tech-mahindra", "name": "Tech Mahindra"},
}


def clean_text(text: str) -> str:
    return re.sub(r'\s+', ' ', text).strip()


def fill_placeholders(text: str) -> str:
    replacements = [
        ('[Name]', 'Arun'),
        ('[city]', 'Chennai'),
        ('[branch]', 'Computer Science'),
        ('[project]', 'college event portal'),
        ('[skill]', 'Python and SQL'),
        ('[user]', 'students'),
        ('[tech]', 'Java and MySQL'),
        ('[part]', 'the backend API and database'),
        ('[challenge]', 'slow database queries'),
        ('[step]', 'adding proper indexes'),
        ('[improvement]', 'email alerts'),
        ('[number]', '60'),
        ('[cloud service]', 'AWS'),
        ('[specific skill]', 'cloud basics'),
        ('[one real fact]', 'its engineering and R&D services'),
        ('[one real article or news item]', 'Infosys growing its AI and cloud work'),
        ('[Foundation/Advanced]', 'Advanced'),
        ('[a small thing, like a calculator or a class website]', 'a student attendance app'),
        ('[small project or practice]', 'a small attendance app'),
        ('[course or practice]', 'online coding practice'),
        ('[course or small work]', 'mini-projects and practice'),
        ('[name]', 'CampusConnect'),
        ('[problem]', 'manual event sign-ups'),
        ('[task]', 'register online in seconds'),
        ('[feature]', 'a quick search bar'),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text


def split_sentences_to_bullets(text: str, prefix_labels=None) -> str:
    text = fill_placeholders(text.replace('\n', ' ').strip())
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]
    if not sentences:
        return f"• {text}"

    if prefix_labels and len(prefix_labels) <= len(sentences):
        bullets = []
        for i, label in enumerate(prefix_labels):
            if i < len(prefix_labels) - 1:
                bullets.append(f"• {label}: {sentences[i]}")
            else:
                bullets.append(f"• {label}: {' '.join(sentences[i:])}")
        return "\n".join(bullets)
    elif len(sentences) <= 3:
        return "\n".join([f"• {s}" for s in sentences])
    else:
        chunk_size = (len(sentences) + 2) // 3
        b1 = " ".join(sentences[:chunk_size])
        b2 = " ".join(sentences[chunk_size:2 * chunk_size])
        b3 = " ".join(sentences[2 * chunk_size:])
        return "\n".join([f"• {b}" for b in [b1, b2, b3] if b.strip()])


def build_profile_answers(
    q_text: str,
    sample_answer: str,
    if_not_done: str,
    method: str,
    section: str,
    company_name: str,
    key_points: list,
    fresher_resp: str,
) -> dict:
    """
    Build short, crisp, simple-English answers for all 6 profiles using real keywords.
    No dramatic or robotic English — even Experienced & Professional stay natural and spoken.
    """
    kp_str = ", ".join(key_points[:3]) if key_points else "clarity, honesty, teamwork"
    clean_sample = fill_placeholders(clean_text(sample_answer))

    # 1. Simple English (plain everyday words, super crisp)
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', clean_sample) if s.strip()]
    simple_b1 = sentences[0] if sentences else clean_sample
    simple_b2 = sentences[1] if len(sentences) > 1 else f"I keep it simple and focus on {kp_str.lower()}."
    simple_b3 = sentences[2] if len(sentences) > 2 else "That keeps things clear and honest for everyone."
    simple_resp = f"• Direct Point: {simple_b1}\n• What I Do: {simple_b2}\n• Result: {simple_b3}"

    # 2. Internship (student / beginner real example)
    if if_not_done:
        intern_resp = split_sentences_to_bullets(if_not_done)
    else:
        intern_resp = (
            f"• Honest Start: I am a student with no full-time job yet, so I focus on basics and real practice.\n"
            f"• What I Applied: {simple_b1}\n"
            f"• Ready to Learn: At {company_name}, I will listen carefully, ask clear questions, and learn fast."
        )

    # 3. Experienced (simple spoken English + real workplace keywords: ownership, sprint, SLA, production, handover)
    if section == "Intro Questions":
        exp_resp = (
            f"• Current Role: I have worked on real client modules, owning features from build to production support.\n"
            f"• Key Strength: {simple_b1} In my last team, I focused on {kp_str.lower()}.\n"
            f"• Next Step: I want to bring this hands-on sprint experience to {company_name} and mentor juniors too."
        )
    elif section == "Behavioral Questions":
        exp_resp = (
            f"• Situation & Task: On a live client sprint, we hit a similar issue that risked our release timeline.\n"
            f"• Action (Ownership): {simple_b1} I aligned with my lead, checked the facts, and fixed it with the team.\n"
            f"• Result: We met our SLA on time and added a quick checklist so the team wouldn't repeat it."
        )
    elif section == "Critical Thinking Questions":
        exp_resp = (
            f"• Check Impact: First, I check the real user impact, deadline, and logs before touching production.\n"
            f"• Decide & Escalate: {simple_b1} I never guess alone—I loop in my lead with clear options.\n"
            f"• Follow-Up: Once resolved, I document the root cause and update the client or owner."
        )
    elif section == "Puzzle Questions":
        exp_resp = (
            f"• Core Logic: {simple_b1}\n"
            f"• Step-by-Step: {' '.join(sentences[1:]) if len(sentences) > 1 else 'Break the problem into smaller cases and eliminate wrong paths.'}\n"
            f"• Sanity Check: Always test boundary cases before giving the final number."
        )
    else:
        exp_resp = (
            f"• Company Fit: {simple_b1}\n"
            f"• Work Experience: With my project delivery background, I value clear timelines, code reviews, and client trust.\n"
            f"• Growth Goal: At {company_name}, I want to take module ownership and deliver reliable work."
        )

    # 4. Technical (simple English + engineering keywords: logs, API, database, test cases, edge cases, docs)
    if section == "Puzzle Questions":
        tech_resp = (
            f"• Approach: {simple_b1}\n"
            f"• Algorithm / Steps: {' '.join(sentences[1:]) if len(sentences) > 1 else 'Reduce the search space cleanly step by step.'}\n"
            f"• Edge Case Check: Verify the smallest and worst-case inputs so the logic holds."
        )
    elif section == "Company & Role Questions":
        tech_resp = (
            f"• Tech View: {simple_b1}\n"
            f"• Engineering Practice: I focus on clean APIs, database basics, Git workflow, and writing unit tests.\n"
            f"• Upskilling: I read official docs and build small working demos to keep my skills sharp."
        )
    else:
        tech_resp = (
            f"• Verify Facts: {simple_b1}\n"
            f"• Technical Step: I check logs, reproduce the issue with small test inputs, and read the docs before changing code.\n"
            f"• Prevention: After fixing, I add a test case and share a short note with the team."
        )

    # 5. Professional (polite, calm, crisp workplace English + keywords: clarity, timeline, respect, trust)
    prof_resp = (
        f"• Clear Stand: {simple_b1}\n"
        f"• Team & Timeline: I communicate early, respect teammates, and keep updates short and factual.\n"
        f"• Outcome: That builds client trust and keeps {company_name} project work on schedule."
    )

    return {
        "fresher": fresher_resp,
        "internship": intern_resp,
        "experienced": exp_resp,
        "technical": tech_resp,
        "simple": simple_resp,
        "professional": prof_resp,
    }


def parse_pdf():
    doc = pymupdf.open(PDF_PATH)
    full_text = ""
    for i in range(len(doc)):
        page_txt = doc[i].get_text()
        page_txt = re.sub(
            r'CODEXPETRA\s+\|\s+HR Interview Preparation Portal\s+\|\s+IT Services Companies\s+Page \d+',
            '',
            page_txt,
        )
        full_text += f"\n{page_txt}"

    pattern = r'([A-Z]{3,4}-\d{2})'
    matches = list(re.finditer(pattern, full_text))
    catalog = []

    for idx in range(len(matches)):
        code = matches[idx].group(1)
        company_prefix = code.split("-")[0]
        q_num = int(code.split("-")[1])
        company_info = COMPANY_MAP[company_prefix]

        start = matches[idx].end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(full_text)
        block = full_text[start:end].strip()

        m_method = re.search(r'Method:\s*(.*?)(?=\n(?:Sample answer|Solution))', block, re.DOTALL)
        method = m_method.group(1).strip().replace('\n', ' ') if m_method else ''
        q_text = block[:m_method.start()].strip().replace('\n', ' ') if m_method else block.split('\n')[0]

        m_ans = re.search(
            r'(?:Sample answer|Solution)\s*\n(.*?)(?=\n(?:If you haven\'t done this:|How to think:|You can mention:|Key points:|Avoid:|$))',
            block,
            re.DOTALL,
        )
        sample_answer = m_ans.group(1).strip() if m_ans else ''

        m_not_done = re.search(
            r'If you haven\'t done this:\s*\n(.*?)(?=\n(?:You can mention:|Key points:|Avoid:|$))',
            block,
            re.DOTALL,
        )
        if_not_done = m_not_done.group(1).strip() if m_not_done else ''

        m_how_think = re.search(r'How to think:\s*(.*?)(?=\n(?:Avoid:|$))', block, re.DOTALL)
        how_think = m_how_think.group(1).strip() if m_how_think else ''

        m_mention = re.search(r'You can mention:\s*(.*?)(?=\n(?:Key points:|Avoid:|$))', block, re.DOTALL)
        you_can_mention = m_mention.group(1).strip() if m_mention else ''

        m_kp = re.search(r'Key points:\s*(.*?)(?=\n(?:Avoid:|$))', block, re.DOTALL)
        raw_kp = m_kp.group(1).strip().replace('\n', ' ') if m_kp else ''
        key_points = [k.strip() for k in re.split(r'[,|•]', raw_kp) if k.strip()]
        if not key_points:
            key_points = ["Clear speaking", "Real example", "Honest attitude"]

        m_avoid = re.search(r'Avoid:\s*(.*)', block, re.DOTALL)
        raw_avoid = m_avoid.group(1).strip().replace('\n', ' ') if m_avoid else ''
        common_mistakes = [a.strip() for a in re.split(r'[;•]|\.\s+(?=[A-Z])', raw_avoid) if a.strip()]
        if not common_mistakes:
            common_mistakes = ["Memorized textbook lines", "Speaking without a real example"]

        personalization = (
            you_can_mention
            if you_can_mention
            else (how_think if how_think else "Swap in your own project, tool, or college example.")
        )

        is_star = False
        if 1 <= q_num <= 8:
            section = "Intro Questions"
            if "relocat" in q_text.lower() or "shift" in q_text.lower():
                category = "work-ethic-relocation"
            elif any(w in q_text.lower() for w in ["strength", "weakness", "gap", "backlog", "three words", "communication"]):
                category = "personal-background"
            elif any(w in q_text.lower() for w in ["why", "track", "values", "five years"]):
                category = "career-goals-fit"
            else:
                category = "introductions"
        elif 9 <= q_num <= 14:
            section = "Behavioral Questions"
            category = "behavioral-teamwork"
            is_star = True
        elif 15 <= q_num <= 20:
            section = "Critical Thinking Questions"
            category = "critical-engineering-judgment"
        elif 21 <= q_num <= 24:
            section = "Puzzle Questions"
            category = "puzzles-analytical-riddles"
        else:
            section = "Company & Role Questions"
            category = "career-goals-fit"

        if "STAR" in method:
            why_it_works = "Uses STAR (Situation, Task, Action, Result) in under 90 seconds—clear facts, zero blame, real lesson."
        elif "PPF" in method:
            why_it_works = "Uses PPF (Present, Past, Future)—answers who you are, what you built, and why this company in 45 seconds."
        elif "Claim + Proof" in method:
            why_it_works = "Uses Claim + Proof—one strength backed by one true story beats five empty buzzwords."
        elif "Real flaw + Fix" in method:
            why_it_works = "Uses Real Flaw + Fix—shows honest self-awareness and an active habit fixing it."
        elif "CDC" in method:
            why_it_works = "Uses CDC (Clarify, Decide, Communicate)—shows you check facts first and loop in your lead early."
        elif "Think aloud" in method:
            why_it_works = "Uses Think Aloud—restates the puzzle, shows step-by-step logic, and checks the final answer."
        elif "Fact + Link" in method:
            why_it_works = "Uses Fact + Link—shares one verified company fact and ties it to your own goal."
        else:
            why_it_works = "Short, honest, and spoken naturally without memorized fluff."

        # Fresher response
        if is_star and "(S)" in sample_answer:
            s_match = re.search(r'(.*?)\(S\)\.?', sample_answer, re.DOTALL)
            t_match = re.search(r'\(S\)\.?(.*?)\(T\)\.?', sample_answer, re.DOTALL)
            a_match = re.search(r'\(T\)\.?(.*?)\(A\)\.?', sample_answer, re.DOTALL)
            r_match = re.search(r'\(A\)\.?(.*)', sample_answer, re.DOTALL)
            sit = clean_text(s_match.group(1)) if s_match else "In our college project,"
            tsk = clean_text(t_match.group(1)) if t_match else "I had to solve the core issue."
            act = clean_text(a_match.group(1)) if a_match else "I tested step by step."
            res = clean_text(r_match.group(1)).replace('(R).', '').replace('(R)', '') if r_match else "We finished on time."
            fresher_resp = f"• Situation: {sit}\n• Task: {tsk}\n• Action: {act}\n• Result: {res}"
            star_fields = {"situation": sit, "task": tsk, "action": act, "result": res}
        elif "PPF" in method:
            fresher_resp = split_sentences_to_bullets(sample_answer, prefix_labels=["Present", "Past", "Future"])
            star_fields = {}
        elif "CDC" in method:
            fresher_resp = split_sentences_to_bullets(sample_answer, prefix_labels=["Clarify", "Decide", "Communicate"])
            star_fields = {}
        elif 21 <= q_num <= 24:
            fresher_resp = split_sentences_to_bullets(sample_answer, prefix_labels=["Approach", "Steps", "Check"])
            star_fields = {}
        else:
            fresher_resp = split_sentences_to_bullets(sample_answer)
            star_fields = {}

        profile_responses = build_profile_answers(
            q_text=q_text,
            sample_answer=sample_answer,
            if_not_done=if_not_done,
            method=method,
            section=section,
            company_name=company_info["name"],
            key_points=key_points,
            fresher_resp=fresher_resp,
        )

        slug = f"{company_info['slug']}-{re.sub(r'[^a-z0-9]+', '-', q_text.lower()).strip('-')}"[:90].strip('-')

        q_obj = {
            "id_code": code,
            "text": q_text,
            "slug": slug,
            "category": category,
            "company": company_info["slug"],
            "section": section,
            "method": method,
            "is_star_method": is_star,
            "is_featured": q_num in [1, 2, 5, 9, 15, 21, 25],
            "key_points": key_points[:4],
            "why_it_works": why_it_works,
            "common_mistakes": common_mistakes[:3],
            "personalization_tips": personalization,
            "star_breakdown": star_fields,
            "answers": {
                "fresher": {
                    "sample_response": profile_responses["fresher"],
                    "key_points": key_points[:4],
                    "why_it_works": why_it_works,
                    "common_mistakes": common_mistakes[:3],
                    "personalization_tips": personalization,
                },
                "internship": {
                    "sample_response": profile_responses["internship"],
                    "key_points": ["Real student/college example", "No fake experience", "Eager to learn"],
                    "why_it_works": "Uses a genuine college, lab, or personal example—interviewers value honesty over grand stories.",
                    "common_mistakes": ["Inventing fake internships", "Apologizing for being a beginner"],
                    "personalization_tips": "Use any real lab, class assignment, study group, or home responsibility.",
                },
                "experienced": {
                    "sample_response": profile_responses["experienced"],
                    "key_points": ["Ownership & SLA focus", "Simple spoken English", "Real production keywords"],
                    "why_it_works": "Uses simple, direct English with real work keywords (ownership, sprint, SLA, root cause)—confident without sounding dramatic.",
                    "common_mistakes": ["Using heavy corporate jargon", "Blaming your old team"],
                    "personalization_tips": "Swap in one real metric or sprint example from your job.",
                },
                "technical": {
                    "sample_response": profile_responses["technical"],
                    "key_points": ["Verify with logs & tests", "Clear engineering steps", "Read docs first"],
                    "why_it_works": "Shows calm, step-by-step engineering thinking in plain English.",
                    "common_mistakes": ["Throwing buzzwords without depth", "Skipping edge cases"],
                    "personalization_tips": "Name the exact language, database, or tool you used.",
                },
                "simple": {
                    "sample_response": profile_responses["simple"],
                    "key_points": ["Plain everyday words", "Short crisp sentences", "Natural spoken tone"],
                    "why_it_works": "Easy to speak aloud without stumbling—sounds 100% human and genuine.",
                    "common_mistakes": ["Trying to sound overly formal", "Speaking too fast"],
                    "personalization_tips": "Say it the exact way you would explain it to a friend.",
                },
                "professional": {
                    "sample_response": profile_responses["professional"],
                    "key_points": ["Calm & polite tone", "Clear timelines", "Team & client trust"],
                    "why_it_works": "Balanced, respectful, and crisp—shows maturity without stiff textbook phrasing.",
                    "common_mistakes": ["Sounding robotic or defensive", "Over-explaining"],
                    "personalization_tips": "Keep your tone steady and tie it to team or client trust.",
                },
            },
        }
        catalog.append(q_obj)

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    print(f"Regenerated {len(catalog)} question-specific simple-English profiles into {OUT_JSON}")


if __name__ == "__main__":
    parse_pdf()
