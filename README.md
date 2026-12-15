# Study Workbench

> Reusable methodology and templates for AI study workspaces in ChatGPT Projects and Google NotebookLM.

Study Workbench turns a subject's real sources into three documents (tutor instructions, a source index, and a session roadmap) that configure an AI tutor in **ChatGPT Projects** or **Google NotebookLM**, for students and self-learners in engineering, technology, software development, and English. The repository and its docs are in English; the study workflow and templates are in neutral Spanish, with a configurable language policy for bilingual study or English immersion.

## Key capabilities

- **Multidisciplinary profiles:** on-demand domain profiles for quantitative engineering, theory and systems, technology and software development, and English adapt the tutor to each subject without bloating the core template.
- **Dual-platform output:** one generation workflow targets ChatGPT Projects or Google NotebookLM, with a platform adapter for each one's real limits, export formats, and setup steps.
- **Zero-pressure interactive pedagogy:** chunked sessions that wait for the student, `Demostración → Guiado → Autónomo` modalities, `🟢🟡🔴⚫` activity prioritization, stepped first-error feedback, a visible reference sheet during practice, and no visible hours or deadlines.
- **Single-source-of-truth templates:** every rule lives in one file, and an automated check keeps the base instructions plus either export block at or below 6,200 characters, leaving at least 1,800 characters for topic-specific rules under ChatGPT's 8,000-character limit.

## Architecture

```text
GENERAR.md
  + plantillas/            instructions, export presets, index, roadmap
  + 1 perfiles/*.md        domain profile (2 at most for hybrid topics)
  + 1 plataformas/*.md     platform adapter
        |
        v
INSTRUCCIONES.md  ->  Project Instructions   | Configure chat -> Custom
INDICE.md         ->  Project Sources        | notebook source
ROADMAP.md        ->  Project Sources        | notebook source
        |
        v
ChatGPT Projects  /  Google NotebookLM
```

Each study session can start without memory of earlier ones, so the stable context lives in the instructions and sources, never in live-edited progress logs. When the goal or sources change, the documents are regenerated and replaced, and the final instructions always stay at or below 8,000 characters.

## Repository structure

| Path                            | Responsibility                                                              |
| ------------------------------- | --------------------------------------------------------------------------- |
| `README.md`                     | Public overview, platform comparison, and quick start                       |
| `AGENTS.md`                     | Maintainer rules for agents working on this repository                      |
| `GENERAR.md`                    | Generation, iteration, and regeneration procedure the AI generator follows  |
| `plantillas/`                   | Core templates: tutor instructions, export presets, source index, roadmap   |
| `perfiles/`                     | On-demand domain adaptation profiles                                        |
| `plataformas/`                  | Platform adapters for ChatGPT Projects and Google NotebookLM                |
| `scripts/validate_workbench.py` | Zero-dependency validator for repository conventions and instruction budget |
| `.github/workflows/ci.yml`      | `Quality` and `CI Gate` jobs that run the validator on pull requests        |

## Supported learning domains

| Profile                                                             | Typical subjects                                                                      |
| ------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| [`ingenieria-cuantitativa.md`](perfiles/ingenieria-cuantitativa.md) | Mathematics, physics, quantitative algorithms, quantitative economics                 |
| [`teoria-y-sistemas.md`](perfiles/teoria-y-sistemas.md)             | Conceptual economics, operating and distributed systems, systems engineering, theory  |
| [`tecnologia-y-desarrollo.md`](perfiles/tecnologia-y-desarrollo.md) | Programming languages, frameworks, tools, applied algorithms, software engineering    |
| [`idiomas-ingles.md`](perfiles/idiomas-ingles.md)                   | General, academic, and technical English; reading, writing, grammar, exam preparation |

Hybrid topics combine at most two profiles, for example algorithms (quantitative engineering + technology and development) or quantitative economics (quantitative engineering + theory and systems).

## Platform comparison

| Aspect            | ChatGPT Projects                                                   | Google NotebookLM                                                                 |
| ----------------- | ------------------------------------------------------------------ | --------------------------------------------------------------------------------- |
| Instruction limit | 8,000 characters in Project Instructions                           | 10,000 characters in Configure chat (kept at or below 8,000 for portability)      |
| Source cap        | 5 files (Free), 25 (Plus), 40 (Pro, Team, Enterprise)              | 50 sources (Free), 100 (Google AI Plus), 300 (Google AI Pro), 500–600 (Ultra)     |
| Source formats    | PDF, text documents, Markdown, spreadsheets, presentations, images | PDF, Google Docs and Slides, Markdown, TXT, pasted text, web URLs, YouTube, audio |
| Export outputs    | PDF generated in chat from the export presets                      | Markdown saved as notes or exported to Google Docs; Studio outputs                |
| Session model     | A new chat per session; documents replaced manually in Sources     | One continuous notebook chat with per-session source selection                    |

Platform limits change over time; each adapter in `plataformas/` tells the generator to confirm them against the official help.

## Quick start

### ChatGPT Projects

1. Create a Project and upload the subject's sources with descriptive names (syllabus, theory, practice sheets, past exams, official docs).
2. In a new chat inside the Project, with this repository connected or its files attached, ask the generator to follow `GENERAR.md`:

   > Sigue `GENERAR.md` del study-workbench y genera los documentos básicos de [materia o tema] para ChatGPT Projects. Objetivo: [entender / rendir / aplicar en un proyecto]. Tiempo: [lo que tengas]. Me cuesta [subtema o dificultad].

3. Review the source inventory, then iterate until the three documents are final.
4. Paste `INSTRUCCIONES.md` into the Project Instructions and upload `INDICE.md` and `ROADMAP.md` to Sources.
5. Study in one new chat per session («empecemos día 1»). Regenerate and replace the documents when the goal or sources change.

### Google NotebookLM

1. Create a notebook and add the subject's sources: PDFs, Google Docs, web URLs, YouTube links, or audio. For self-directed topics without course files, add 2–4 initial sources (such as official docs or reference videos) because NotebookLM grounds answers in loaded sources.
2. Generate the documents either directly in NotebookLM (add `GENERAR.md`, `plantillas/`, one profile, and `plataformas/notebooklm.md` as temporary sources) or in ChatGPT or a coding agent with `plataforma: NotebookLM`:

   > Sigue `GENERAR.md` del study-workbench y genera los documentos básicos de [materia o tema] para Google NotebookLM. Objetivo: [entender / rendir / aplicar en un proyecto]. Tiempo: [lo que tengas]. Me cuesta [subtema o dificultad].

3. Paste `INSTRUCCIONES.md` into **Configure chat → Custom**.
4. Save `INDICE.md` and `ROADMAP.md` as separate sources (**Save to note → Convert to source** from separate turns, or paste each one as its own copied-text source) and remove any temporary workbench sources.
5. Check only the sources for the current session (listed in `ROADMAP.md`), use **Studio** for focused study aids, and regenerate when the scope shifts.

## Quality

```bash
python scripts/validate_workbench.py
```

`Verify` and the `CI Gate` workflow run the same zero-dependency validator, which checks required files, text and Markdown hygiene (including aligned tables and `@AGENTS.md` shims), internal links, neutral Spanish in study files, and the instruction character budget.

## Contributions

This personal study workbench is public for reference. Issues and pull requests are closed to outside contributions. Fork it if you want to adapt it.

Never commit course materials, personal data, or credentials to this repository or a fork of it.

## License

[MIT](LICENSE)
