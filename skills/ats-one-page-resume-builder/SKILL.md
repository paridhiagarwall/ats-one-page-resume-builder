---
name: ats-one-page-resume-builder
description: Build a clean, one-page, ATS-friendly resume PDF for any role (product manager by default, plus engineering, data, design, marketing and others). Interviews the user once, writes strong bullets, checks the numbers for logic and repetition, and builds the PDF with a bundled script. Use this skill whenever the user wants to create, rewrite, tighten, tailor or ATS-check a resume or CV, make it fit one page, add skills, awards or metrics, or match it to a job description, even if they only say "help me with my resume", "make my CV better" or "I'm applying for a PM role".
---

# Resume Maker

Builds a one-page A4 resume the way a good recruiter wants to read it: short bullets with real results, plain structure that ATS tools parse, no clutter. Everything below was learned from tuning a real resume over many rounds, so the defaults already avoid the common mistakes. Do not make the user repeat details the skill already knows.

## Workflow

### 1. Intake: ask once, in one message

Accept whatever the user has: an old resume (PDF or text), a LinkedIn export, notes, or a job description (JD). Read it first so you only ask for what is missing. Then ask for the gaps in a single batch:

- Target role and level, and a JD if they have one (it drives keywords)
- Per job: company, location, title, dates, what they owned, tools used, team size
- Real numbers for each job: users, volume, % change, time saved, counts of features, documents, clients
- Skills and tools they have actually used, plus domains (B2B, B2C, fintech, e-commerce, and so on)
- Awards, recognitions, and launches they are proud of
- Education (school, degree; ask whether to show years)
- Contact: phone, email, LinkedIn, GitHub or portfolio, and whether to show a location

### 2. Keep the facts honest

A resume is a document employers rely on, and invented facts end badly in interviews or background checks.

- Never invent employers, titles, dates, degrees or awards.
- Use the user's real numbers. If they ask you to estimate ("do it your own"), make figures plausible and consistent with each other, then list every estimated figure at the end and tell them to confirm each one before sending.
- Write bullets about work the user did. When a skill appears in the skills list, make sure at least one bullet backs it, or ask whether to drop it.

### 3. Write the content

Read `references/writing-rules.md` before drafting. The main rules, in short:

- Section order for 3 to 6 years of experience: Summary, Core Competencies, Work Experience, Awards and Achievements, Education.
- Summary: 3 lines covering the whole career, with one headline result from each company.
- Bullets: one idea each, 1.5 lines at most (about 175 characters). Split longer ones. Start each with a different verb, present tense for the current job and past tense for earlier jobs.
- Numbers: each figure should add up with the others (for example, per-company feature counts should cover the summary total) and no round number should repeat across bullets.
- Skills: group into labelled rows, one plain comma list per row, no synonyms or repeats.
- Brackets: use sparingly, only for short acronym expansions.

For a role other than PM, read `references/role-guides.md` for the competency rows and keywords that fit it.

### 4. Build the PDF

The paths below are relative to the folder that holds this SKILL.md (when installed as a plugin, that is the skill folder inside the plugin cache), so run the commands from that folder or give the full path. Copy `assets/resume.template.json` to the user's working folder, fill it with their content, then build:

```bash
pip install reportlab pymupdf        # once
brew install --cask font-carlito     # once, on macOS
python3 scripts/build_resume.py resume.json Name.pdf --check --preview
```

The script lays out the page, starts at 11pt and shrinks the font in 0.1pt steps until it fits one page. It prints warnings for long bullets, repeated verbs, repeated numbers, a missing visible email, and a font under 10pt. Read the preview PNG and look at it: check orphan words on a line of their own, uneven gaps and spacing. If the font drops under about 10pt, cut words instead of shrinking further, because small type reads as clutter.

### 5. Check before handing over

Run through `references/ats-checklist.md`. Then give the user:

- The PDF path
- A short list of anything estimated, drafted or assumed that they must verify
- An offer to score the resume against a specific JD and tune keywords

## Iterating

Users change their mind often. Apply each change to the JSON, rebuild, and re-run `--check`. After every change re-read the whole text for new repeats of words, numbers and verbs, because small edits quietly create them.

## Sharing

The whole skill is self-contained: this file, `scripts/build_resume.py`, the template and the references. It contains no personal data, so it can be shared as is.
