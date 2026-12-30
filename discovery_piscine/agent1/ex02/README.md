# HR Recruiter Project

## Format Tests

Three different output formats were tested using the same candidate profile.

### Format A — Labeled Fields

The AI was instructed to respond using three fixed fields: PROFILE, STRENGTHS, and WATCH OUT.

### Format B — Bullet List

The AI was instructed to respond using bullet points only, with no introduction or conclusion.

### Format C — One-Line Verdict

The AI was instructed to respond with exactly one sentence starting with SHORTLIST or PASS.

### Recommendation

I recommend the labeled fields format because it provides clear and consistent sections for every candidate. It is also ATS-friendly because software can easily identify and extract information using the same field names.

---

## First Card — User Prompt Template

The USER_PROMPT_TEMPLATE is different from the USER_PROMPT in article.py because it contains a `{candidate_profile}` placeholder that is automatically replaced with the actual candidate's information. This allows the same prompt instructions to be reused for multiple candidates, ensuring consistent and structured results without writing a new prompt for every CV.

### First Candidate

Exercise 02 processes the first candidate in candidates.txt, Sophie Bernard. The generated candidate card uses a consistent structure containing her name, current role, skills, and recruiter verdict.