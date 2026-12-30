# Y Combinator company research skill

An **agent skill** for AI assistants such as Claude and Cursor. It researches a Y Combinator company before a job application: funding, founders, product, open roles, and what to say in the application.

The repository name is older than its contents. There is no customer support workflow here. For one, see [agentic-ai-customer-support-system](https://github.com/nirajmohabey/agentic-ai-customer-support-system).

**Author:** [Niraj Mohabey](https://github.com/nirajmohabey) — this project was created and is maintained by the owner.

**Repository:** [github.com/nirajmohabey/Customer-Support-Agent-Workflow](https://github.com/nirajmohabey/Customer-Support-Agent-Workflow)

## What’s in this repo

| Location | Skill | Description |
|----------|--------|-------------|
| `Skills/YC_Company_Analysis/` | **YC Company Analyzer** | Researches Y Combinator companies for job applications: company intelligence (funding, founders, product, bottlenecks), AI/ML job analysis (roles, skills, tech stack), and application strategy. Use when analyzing a YC company, researching YC jobs, or preparing for [Work at a Startup](https://www.workatastartup.com). |

## Skill structure

Each skill lives in its own folder and includes:

- **`SKILL.md`** (required) — YAML frontmatter (`name`, `description`) plus markdown instructions for when and how to use the skill.
  Some hosts require the installed folder to match `name`. For those, copy `Skills/YC_Company_Analysis/` to a folder called `yc-company-analyzer`.
- **`reference/`** (optional) — Docs, templates, and checklists the skill can reference (e.g. job-analysis templates, application templates, data sources).
- **`scripts/`** (optional) — Executable helpers for repeatable or fragile steps.

Skills are intended to be loaded by your agent/runtime when relevant to the user’s request (e.g. by name or description).

## Research must stay read-only

The YC analyzer separates public evidence gathering from private drafting. Configure the host to run retrieval in an isolated context with read-only public search and fetch tools. Do not give it access to private files, account sessions, message senders or write tools. Pass only reviewed fact records into the drafting context and disable external tools there. If the host cannot isolate these steps, use manual research and reviewed facts only.

The host must require a separate human confirmation for each external send, submission, post or profile change. This repository supplies instructions. The consuming application controls tool access and approval prompts.

## Using skills

- **YC Company Analyzer**: Ask the agent to analyze a specific YC company, research AI/ML roles at YC startups, or prepare for applications on Work at a Startup. The skill walks through company intelligence, job analysis, and application strategy.

## Adding a new skill

1. Add a new folder under `Skills/` (e.g. `Skills/MySkill/`).
2. Create `SKILL.md` with frontmatter and clear instructions (see `Skills/YC_Company_Analysis/SKILL.md` and its references for the expected format and structure).
3. Optionally add `reference/`, `scripts/`, or other assets.
4. Run `python -m unittest discover tests` to check the frontmatter and relative links.
5. Register or configure the skill in your agent environment so it can be selected when relevant.

## License

No license file has been added yet, for the repository or for the skill.
