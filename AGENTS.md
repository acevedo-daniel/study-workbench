# Study Workbench - Agent Instructions

**If you are an AI tutor/generator creating or regenerating a study workspace:** follow [GENERAR.md](GENERAR.md); this file is for repository maintainers.

## Project

`study-workbench` is a versioned, zero-dependency methodology and template set for setting up multidisciplinary AI study workspaces in ChatGPT Projects and Google NotebookLM. It is guided by the principle *standardize structure and quality; adapt pedagogy to each domain*.

## Commands

| Task                     | Command                                                                          |
| ------------------------ | -------------------------------------------------------------------------------- |
| Verify (local validator) | `python scripts/validate_workbench.py` (`python3` where `python` is unavailable) |

## Key paths

Every rule lives in one file; update it at its source rather than copying it.

| File                            | Single source of truth for                                                   |
| ------------------------------- | ---------------------------------------------------------------------------- |
| `plantillas/instrucciones.md`   | Core pedagogical rules, evidence priority, and protected student preferences |
| `plantillas/documentos.md`      | Platform-specific study output presets and export constraints                |
| `plantillas/indice.md`          | Source inventory schema (`INDICE.md`), source roles, and no-sources handling |
| `plantillas/roadmap.md`         | Sequence-based study roadmap schema (`ROADMAP.md`) and `🟢🟡🔴⚫` marks      |
| `perfiles/*.md`                 | On-demand domain adaptation profiles (quantitative, theory, dev, English)    |
| `plataformas/*.md`              | Platform adapters for ChatGPT Projects and Google NotebookLM                 |
| `GENERAR.md`                    | End-to-end generation, iteration, and regeneration workflow and checklist    |
| `README.md`                     | Public repository overview, platform comparison, and student quick start     |
| `scripts/validate_workbench.py` | Zero-dependency repository hygiene, link, voseo, and character-budget checks |

If the generation or study workflow changes, update `GENERAR.md`, the affected `plataformas/*.md`, and `README.md` together.

## Technology

- **Templates & workflows:** Markdown in neutral Spanish (`tú`), with an explicit configurable language policy slot for English or bilingual study.
- **Maintainer & public docs:** Markdown in clear professional English.
- **Validation:** Python 3 standard library script (`scripts/validate_workbench.py`, zero external dependencies).
- **CI:** GitHub Actions (`Quality` and `CI Gate`).

## Code rules

- Every rule lives in one file; update it at its source rather than copying it.
- Respect platform constraints: ChatGPT Projects caps Instructions at 8,000 characters and cannot edit Sources from chat; NotebookLM caps Configure chat at 10,000 characters and cannot compile PDFs from chat. Never design live-updating progress tables or state logs inside Sources.
- Preserve core student preferences in `plantillas/instrucciones.md` (zero time pressure, interactive chunked blocks, `Demostración → Guiado → Autónomo`, visible topic reference/formula sheet, `🟢🟡🔴⚫` classification, stepped first-error correction) unless the user explicitly asks to change them.
- Keep the `plantillas/instrucciones.md` body plus either platform export block in `plantillas/documentos.md` at or below 6,200 characters.
- Require evidence of a recurring cross-domain need before promoting a domain-specific adaptation into core templates.
- Keep the repository free of subject folders, external dependencies, course materials, personal data, and credentials.
- Text hygiene: UTF-8 without BOM, LF endings (CRLF only for `.ps1`, `.cmd`, `.bat`), no trailing whitespace, single final newline, at most one H1 outside code fences (import-only shims have none), no skipped heading levels, language tag on every code fence, aligned Markdown tables.

## Always

- Run the Verify command before reporting work as done; never claim a check passed unless it ran.
- If the same check fails after two fix attempts, stop and report the command, the output, and your hypothesis.
- Never weaken, skip, or retry a check to make it pass.
- Engineering artifacts (code, maintainer/public docs, branches, commits, PRs) are in English; study workflows, templates, domain profiles, and platform adapters are in neutral Spanish (`tú`).
- Planning labels (phase, task, and milestone numbers) never appear in branches, commits, PRs, files, or identifiers.
- Current repository files are evidence of what exists; never cite unverified paths or claim behavior from uninspected files.
- `local-docs/` is git-ignored and never linked from tracked files: active plans in `execution/`, issue drafts in `issues/`, human-kept material in `keep/`, and every other agent-written file (scripts, PR text, screenshots, build output) in `tmp/`. Deleting `tmp/` contents, plans whose PRs merged, and posted issue drafts needs no confirmation; never delete `keep/`.

## Ask before

- Changing CI workflows, repository settings, or branch protection.
- Deleting tracked files.
- Weakening or removing protected student preferences.
- Adding, removing, or upgrading external dependencies.
- Creating Git branches, commits, pushes, or pull requests that were not requested.

## Skills

| Work                                                 | Skill                 |
| ---------------------------------------------------- | --------------------- |
| Plan a feature, phase, or refactor                   | `plan-implementation` |
| Implement a planned task, fix, or feature            | `implement-task`      |
| Set up or change CI or protect main                  | `setup-ci`            |
| Branch, commit, PR, or merge text                    | `git-delivery`        |
| Bootstrap or audit this project against the playbook | `apply-playbook`      |
| Record a recurring agent mistake                     | `record-lesson`       |
