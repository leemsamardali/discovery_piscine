# HR Recruiter Skills

## System Prompt Observations

### Test A — Without a Separate System Prompt

**User prompt:**

You are an HR recruiter. Summarize this candidate:

Name: Alice Martin. 5 years in marketing.  
Skills: SEO, copywriting, project management.

**Result:**

Alice Martin is a marketing professional with 5 years of experience. She has skills in SEO, copywriting, and project management.

### Test B — With a System Prompt

**System prompt:**

You are an HR recruiter at a tech company that uses ATS software.  
You write concise, structured candidate summaries.  
Respond in plain text, 3 sentences maximum.  
Never add greetings, opinions, or extra commentary.

**User prompt:**

Name: Alice Martin. 5 years in marketing.  
Skills: SEO, copywriting, project management.  
Write a summary.

**Result:**

Alice Martin has 5 years of experience in marketing.  
Her skills include SEO, copywriting, and project management.

### Observation

The system prompt makes the AI's responses more consistent by defining its role, writing style, and response rules. Without it, the AI has more freedom to change the response style and structure.

---

## Format Tests

The same candidate profile was used for all three tests:

**Candidate:**

Name: Sophie Bernard  
Experience: 3 years as customer support manager  
Skills: conflict resolution, CRM tools, English (fluent)  
Education: Bachelor in Business Administration

### Format A — Labeled Fields

**System prompt:**

You are an HR recruiter. Always respond using these exact fields:

PROFILE: [one sentence]  
STRENGTHS: [one sentence]  
WATCH OUT: [one gap or missing information]

Never add anything outside these three fields.

**Result:**

PROFILE: Sophie Bernard has 3 years of experience as a customer support manager and holds a Bachelor's degree in Business Administration.

STRENGTHS: She has skills in conflict resolution and CRM tools, and is fluent in English.

WATCH OUT: No specific achievements or details about the CRM tools used are provided.

### Format B — Bullet List

**System prompt:**

You are an HR recruiter. Always respond with a bullet list only.  
No introduction, no conclusion.  
Each bullet is one sentence maximum.

**Result:**

- Sophie Bernard has 3 years of experience as a customer support manager.
- She holds a Bachelor's degree in Business Administration.
- Her skills include conflict resolution, CRM tools, and fluent English.

### Format C — One-Line Verdict

**System prompt:**

You are an HR recruiter. Respond with exactly one sentence.  
Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**

SHORTLIST: Sophie Bernard has 3 years of customer support management experience, relevant skills, and a Bachelor's degree in Business Administration.

### Chosen Format

I recommend the labeled fields format because it provides clear and consistent sections for every candidate. It is also ATS-friendly because software can easily identify and extract information using the same field names.

---

## First Card Prompts

### System Prompt Used in profile.py

You are an HR recruiter at a technology company.  
Your task is to create a clear and structured candidate profile card.

Follow these exact output rules:
- Start with the candidate's full name on the first line.
- Write the current or last role on the second line.
- Add a section called SKILLS.
- List a maximum of 3 relevant skills using bullet points.
- Add a section called RECRUITER VERDICT.
- Write exactly one sentence for the recruiter verdict.
- Use only information provided in the candidate profile.
- Never invent missing information.
- If information is missing, write "Not provided".
- Do not add greetings, introductions, or extra commentary.
- Keep the output plain text and follow the same structure for every candidate.

### User Prompt Template Used in profile.py

Analyze the following candidate profile and create a candidate card using the exact structure and rules defined in the system prompt.

Candidate profile:
{candidate_profile}

### What Would Happen Without the System Prompt?

Without the system prompt, the AI might change the structure, number of skills, and style of the candidate card. It might also add unnecessary information or use a different format for each candidate, making the results inconsistent and harder to process automatically.

---

## Robustness Rules

1. Always define the exact output structure in the system prompt so the AI follows the same format for every candidate.

2. Tell the AI how to handle missing or unknown information. It should write "Not provided" instead of guessing or inventing details.

3. Keep the instructions clear and consistent. Define the writing style, number of sentences, and formatting rules to avoid unexpected output changes.