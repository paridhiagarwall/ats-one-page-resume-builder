# ATS One-Page Resume Builder

A Claude skill that builds a clean, one-page, ATS-friendly resume PDF for any role. It works best
for product managers and also covers engineering, data, design, marketing, project management and
business analysis roles.

You answer one batch of questions (or paste your old resume or a job description). The skill writes
tight bullets, checks that your numbers add up and do not repeat, and builds the PDF.

![Sample resume made with the skill](docs/sample-resume.png)

**Use it in Claude.ai (no terminal):** [download the `.skill` file](https://github.com/paridhiagarwall/ats-one-page-resume-builder/releases/latest/download/ats-one-page-resume-builder.skill), then upload it in Claude under Settings, Skills.

## What you get

- One A4 page, one column, justified text, standard headings that applicant tracking systems read
- Section order for experienced candidates: Summary, Core Competencies, Work Experience, Awards and Achievements, Education
- Bullets of 1.5 lines at most, each starting with a different verb
- Checks for repeated words, repeated numbers, long bullets and a missing visible email
- Keyword guidance for a specific job description
- Role guides for PM, software engineer, data, design, marketing, project manager and business analyst

## Install in Claude Code

```
/plugin marketplace add paridhiagarwall/ats-one-page-resume-builder
/plugin install ats-one-page-resume-builder@ats-one-page-resume-builder
```

### Or copy it by hand

Copy the folder `skills/ats-one-page-resume-builder` into `~/.claude/skills/`.

## Use it

Ask Claude in plain words, for example:

- "Make my one-page PM resume. Here is my old resume."
- "Tailor my resume to this job description."
- "Tighten my bullets and check the ATS keywords."

## Requirements for the PDF build

```bash
pip install reportlab pymupdf
brew install --cask font-carlito   # macOS; or set CARLITO_DIR to a folder with the Carlito fonts
```

The Carlito font is a free Calibri-compatible font and is not included in this repo.

## Important

The skill drafts and checks content. Check every fact and number against your own records before you
send a resume. It never invents employers, titles, dates or degrees, and it lists any estimated figure
for you to confirm.

## Layout of this repo

| Path | Content |
|---|---|
| `skills/ats-one-page-resume-builder/SKILL.md` | The skill instructions |
| `skills/ats-one-page-resume-builder/scripts/build_resume.py` | Builds the PDF from a JSON file |
| `skills/ats-one-page-resume-builder/assets/resume.template.json` | Sample resume data (a made-up person) |
| `skills/ats-one-page-resume-builder/references/` | Writing rules, ATS checklist and role guides |
| `.claude-plugin/` | Plugin and marketplace config |

## License

MIT
