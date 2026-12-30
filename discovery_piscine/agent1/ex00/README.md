# Exercise 00: Two Layers, One AI

## System Prompt Observations

### Test A — Everything in One Message

**Prompt:**

You are an HR recruiter. Summarize this candidate:

Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.

**Result:**

Alice Martin is a marketing professional with 5 years of experience. She has skills in SEO, copywriting, and project management.

### Test B — System Prompt First, Then User Message

**System Prompt:**

You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.

**User Prompt:**

Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.

Write a summary.

**Result:**

Alice Martin is a marketing professional with 5 years of experience.
Her skills include SEO, copywriting, and project management.

### Observation

Test A allows the AI to decide how to organize the summary because there are no fixed formatting rules. Test B provides a system prompt that defines the AI's role and output requirements, making the response more controlled and consistent.