# SKILLS.md — HR Recruiter

## System Prompt Observations

**Test A result (everything in one message):**

Alice Martin is a marketing professional with 5 years of experience. She has skills in SEO, copywriting, and project management.

**Test B result (with system prompt):**

Alice Martin is a marketing professional with 5 years of experience. Her skills include SEO, copywriting, and project management.

**Why the system prompt approach is more reliable:**

The system prompt gives the AI fixed instructions about its role, rules, and output format. This makes the results more consistent and predictable when processing multiple CVs, which is important for ATS software and hiring teams.

---

## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose the labeled fields format because it provides a consistent structure that is easy for ATS software to read and extract automatically.

---

## Format Tests

**Format A — Labeled fields:**

System prompt used:
(paste here)

Result:
(paste here)

**Format B — Bullet list:**

System prompt used:
(paste here)

Result:
(paste here)

**Format C — One-line verdict:**

System prompt used:
(paste here)

Result:
(paste here)

**My recommendation to the hiring committee:**
(2 sentences on which format you would choose and why)

---

## First Card

**System prompt used in profile.py:**
(paste here)

**User prompt template used in profile.py:**
(paste here)

**What would happen without the system prompt:**
(2 sentences)

---

## Format Robustness

**Which candidate broke my format:**
(describe what happened)

**How I handled the incomplete profile:**
(describe your fix)

**How I adapted for the prose version (plot twist):**
(describe the change in your system prompt)

**3 rules for writing a robust system prompt:**

1. (rule one)
2. (rule two)
3. (rule three)