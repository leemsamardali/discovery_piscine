# HR Recruiter Project

## Format Tests

Three different output formats were tested using the same candidate profile.

### Format A — Labeled Fields

The AI was instructed to respond using three fixed fields: PROFILE, STRENGTHS, and WATCH OUT.

### Format B — Bullet List

The AI was instructed to respond with bullet points only, without an introduction or conclusion.

### Format C — One-Line Verdict

The AI was instructed to respond with exactly one sentence starting with SHORTLIST or PASS.

### Recommendation

I recommend the labeled fields format because it provides clear and consistent sections for every candidate. It is also ATS-friendly because software can easily identify and extract information using the same field names.

---

## First Card — User Prompt Template

The USER_PROMPT_TEMPLATE is different from the USER_PROMPT in article.py because it contains a `{candidate_profile}` placeholder that is automatically replaced with the actual candidate's information. This allows the same prompt instructions to be reused for multiple candidates, ensuring consistent and structured results without writing a new prompt for every CV.

### First Candidate

Exercise 02 processes the first candidate in candidates.txt, Sophie Bernard. The generated candidate card uses a consistent structure containing her name, current role, skills, and recruiter verdict.

---

## Format Robustness

### Which candidate broke your format and what happened?

The third candidate, whose name and other profile details are unknown, was the most challenging. The profile contains almost no information, so the AI needed clear instructions to avoid inventing details or producing an incomplete candidate summary.

### How I handled the incomplete profile

I updated the system prompts to tell the AI to use "Not provided" for missing information. I also instructed it to explain that there is not enough information to evaluate a candidate when the profile contains no useful details.

### How I adapted the system prompt for the prose version

I kept the same information and recruiter assessment rules but removed field labels, headings, and bullet points. The prose prompt instructs the AI to write complete, professional sentences while keeping the same information and handling missing data consistently.