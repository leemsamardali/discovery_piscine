# Format as a Constraint

## Format Tests

### Profile Used in All Tests

Name: Sophie Bernard

Experience: 3 years as customer support manager

Skills: conflict resolution, CRM tools, English (fluent)

Education: Bachelor in Business Administration

---

### Format A — Labeled Fields

**System Prompt Used:**

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

**Result:**

PROFILE: Sophie Bernard has 3 years of experience as a customer support manager and holds a Bachelor's degree in Business Administration.

STRENGTHS: She has skills in conflict resolution and CRM tools, and is fluent in English.

WATCH OUT: No specific achievements or details about the CRM tools used are provided.

---

### Format B — Bullet List

**System Prompt Used:**

You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

**Result:**

- Sophie Bernard has 3 years of experience as a customer support manager.
- She holds a Bachelor's degree in Business Administration.
- Her skills include conflict resolution, CRM tools, and fluent English.

---

### Format C — One-line Verdict

**System Prompt Used:**

You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**

SHORTLIST: Sophie Bernard has 3 years of customer support management experience, relevant skills, and a Bachelor's degree in Business Administration.

---

### My Recommendation to the Hiring Committee

I recommend the labeled fields format because it provides clear and consistent sections for every candidate. It is also the most ATS-friendly option because software can easily identify and extract information using the same field names.