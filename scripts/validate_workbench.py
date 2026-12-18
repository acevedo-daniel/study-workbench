"""Zero-dependency repository validator for study-workbench."""

from __future__ import annotations

import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = (
    ".gitignore",
    ".editorconfig",
    ".gitattributes",
    "LICENSE",
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "GENERAR.md",
    "plantillas/instrucciones.md",
    "plantillas/documentos.md",
    "plantillas/indice.md",
    "plantillas/roadmap.md",
    "perfiles/ingenieria-cuantitativa.md",
    "perfiles/teoria-y-sistemas.md",
    "perfiles/tecnologia-y-desarrollo.md",
    "perfiles/idiomas-ingles.md",
    "plataformas/chatgpt-projects.md",
    "plataformas/notebooklm.md",
    ".github/workflows/ci.yml",
    "scripts/validate_workbench.py",
    "scripts/test_validate_workbench.py",
)

BINARY_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".ico",
    ".pdf",
    ".woff",
    ".woff2",
    ".ttf",
    ".eot",
    ".avif",
    ".mp4",
    ".zip",
}

CRLF_EXTENSIONS = {".ps1", ".cmd", ".bat"}
SHIM_FILES = {"CLAUDE.md", "GEMINI.md"}
SPANISH_PREFIXES = ("plantillas/", "perfiles/", "plataformas/")

PLACEHOLDER_RE = re.compile(r"<(?:FILL|OPTIONAL):|^(?:# )?TEMPLATE ")
TEMPLATE_STATUS_RE = re.compile(r"^status:\s*template$")
FENCE_RE = re.compile(r"^\s*(?:>\s*)?(`{3,}|~{3,})(.*)$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
VOSEO_RE = re.compile(
    r"\b(vos|sos|ten\u00e9s|pod\u00e9s|quer\u00e9s|hac\u00e9s|sab\u00e9s|"
    r"segu\u00ed|sub\u00ed|peg\u00e1|ped\u00ed|explic\u00e1|"
    r"acompa\u00f1\u00e1s|dec\u00ed|haceme|tomame|decime|contame|pasame|"
    r"us\u00e1|copi\u00e1|borr\u00e1|agreg\u00e1|eleg\u00ed|dej\u00e1|"
    r"mostr\u00e1|revis\u00e1|mir\u00e1|pon\u00e9|ven\u00ed|fijate|"
    r"empez\u00e1|busc\u00e1|guard\u00e1)\b",
    re.IGNORECASE,
)

EXPORT_PLACEHOLDER = "{{SECCION_EXPORTACION_DE_plantillas/documentos.md}}"
LANGUAGE_PLACEHOLDER = "{{POLITICA_DE_IDIOMA}}"
MAX_BASE_INSTRUCTION_CHARS = 6200


def get_tracked_files() -> list[str]:
    """Return tracked repository paths relative to ROOT using git ls-files."""
    output = subprocess.check_output(
        ["git", "ls-files", "-z"],
        cwd=ROOT,
    )
    entries = [entry.decode("utf-8") for entry in output.split(b"\x00") if entry]
    return sorted(entries)


def check_required_files(errors: list[str]) -> None:
    """Verify that all required repository files exist on disk."""
    for rel_path in REQUIRED_FILES:
        if not (ROOT / rel_path).is_file():
            errors.append(f"{rel_path}: missing required file")


def check_text_file(rel_path: str, errors: list[str]) -> str | None:
    """Check encoding, line endings, whitespace, and placeholders for one file."""
    path = ROOT / rel_path
    if not path.is_file() or path.suffix.lower() in BINARY_EXTENSIONS:
        return None

    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{rel_path}: UTF-8 BOM is not allowed")

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(f"{rel_path}: invalid UTF-8 ({exc})")
        return None

    if path.suffix.lower() not in CRLF_EXTENSIONS:
        if b"\r\n" in raw or b"\r" in raw:
            errors.append(f"{rel_path}: expected LF line endings, found CR/CRLF")

    if not raw.endswith(b"\n") or raw.endswith(b"\n\n"):
        errors.append(f"{rel_path}: must end with a single LF newline")

    check_placeholders = rel_path != "scripts/validate_workbench.py"
    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.endswith(" ") or line.endswith("\t"):
            errors.append(f"{rel_path}:{lineno}: trailing whitespace")
        if check_placeholders and (
            PLACEHOLDER_RE.search(line) or TEMPLATE_STATUS_RE.match(line.strip())
        ):
            errors.append(f"{rel_path}:{lineno}: unfilled template placeholder or header")

    return text


def _is_ignored_link(target: str) -> bool:
    return (
        not target
        or target.startswith(("http://", "https://", "mailto:", "#"))
        or "{{" in target
    )


def _check_table_block(
    rel_path: str,
    start_lineno: int,
    block: list[str],
    errors: list[str],
) -> None:
    """Verify pipe positions align visually across rows of a Markdown table."""
    if len(block) < 2:
        return
    expected_positions: list[int] | None = None
    for offset, row in enumerate(block):
        if not (row.startswith("|") and row.endswith("|")):
            errors.append(
                f"{rel_path}:{start_lineno + offset}: Markdown table row must start and end with '|'"
            )
            return
        positions: list[int] = []
        col = 0
        chars = list(row)
        for idx, ch in enumerate(chars):
            if ch == "|":
                positions.append(col)
            if ch == "\ufe0f":
                continue
            char_width = 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
            if idx + 1 < len(chars) and chars[idx + 1] == "\ufe0f":
                char_width = 2
            col += char_width
        if expected_positions is None:
            expected_positions = positions
        elif positions != expected_positions:
            errors.append(
                f"{rel_path}:{start_lineno + offset}: unaligned Markdown table row"
            )


def check_markdown(rel_path: str, text: str, errors: list[str]) -> None:
    """Validate Markdown headings, code-fence tags, tables, shims, and internal links."""
    fence_char: str | None = None
    fence_len = 0
    h1_count = 0
    prev_heading_level = 0
    base_dir = (ROOT / rel_path).parent
    table_start = 0
    table_block: list[str] = []

    for lineno, line in enumerate(text.splitlines(), start=1):
        fence_match = FENCE_RE.match(line)
        if fence_match:
            if table_block:
                _check_table_block(rel_path, table_start, table_block, errors)
                table_block = []
            marker, info = fence_match.group(1), fence_match.group(2).strip()
            if fence_char is None:
                fence_char = marker[0]
                fence_len = len(marker)
                if not info:
                    errors.append(f"{rel_path}:{lineno}: code fence missing language tag")
            elif marker[0] == fence_char and len(marker) >= fence_len and not info:
                fence_char = None
                fence_len = 0
            continue

        if fence_char is not None:
            continue

        if line.startswith("|"):
            if not table_block:
                table_start = lineno
            table_block.append(line)
        elif table_block:
            _check_table_block(rel_path, table_start, table_block, errors)
            table_block = []

        heading_match = HEADING_RE.match(line)
        if heading_match:
            level = len(heading_match.group(1))
            if level == 1:
                h1_count += 1
            if prev_heading_level == 0 and level > 1:
                errors.append(
                    f"{rel_path}:{lineno}: first heading is H{level}, expected H1"
                )
            elif prev_heading_level > 0 and level > prev_heading_level + 1:
                errors.append(
                    f"{rel_path}:{lineno}: skipped heading level "
                    f"H{prev_heading_level} -> H{level}"
                )
            prev_heading_level = level

        stripped_line = INLINE_CODE_RE.sub("", line)
        for link_match in LINK_RE.finditer(stripped_line):
            raw_target = link_match.group(1).strip()
            if raw_target.startswith("<") and ">" in raw_target:
                target = raw_target[1 : raw_target.index(">")]
            else:
                target = raw_target.split()[0] if raw_target else ""

            if _is_ignored_link(target):
                continue

            if "local-docs/" in target or target == "local-docs":
                errors.append(f"{rel_path}:{lineno}: forbidden link to local-docs/")
                continue

            file_part = target.split("#", 1)[0]
            if not file_part:
                continue

            resolved = (base_dir / file_part).resolve()
            if not resolved.exists():
                errors.append(
                    f"{rel_path}:{lineno}: broken relative link '{file_part}'"
                )

    if table_block:
        _check_table_block(rel_path, table_start, table_block, errors)

    if fence_char is not None:
        errors.append(f"{rel_path}: unclosed fenced code block")

    if rel_path in SHIM_FILES:
        if h1_count != 0:
            errors.append(f"{rel_path}: import-only shim must have 0 H1 headings")
        if text.strip() != "@AGENTS.md":
            errors.append(f"{rel_path}: import-only shim must contain only '@AGENTS.md'")
    elif h1_count != 1:
        errors.append(f"{rel_path}: expected 1 H1 heading, found {h1_count}")


def check_spanish_voseo(rel_path: str, text: str, errors: list[str]) -> None:
    """Reject rioplatense voseo verbs in neutral-Spanish study files."""
    for lineno, line in enumerate(text.splitlines(), start=1):
        for match in VOSEO_RE.finditer(line):
            token = match.group(0)
            if token == "SOS":
                continue
            errors.append(
                f"{rel_path}:{lineno}: rioplatense voseo '{token}' found; use neutral 'tu'"
            )


def _extract_platform_block(
    docs_text: str, platform: str, errors: list[str]
) -> str | None:
    heading = f"## Para el tutor — {platform}"
    sections = re.split(r"(?m)(?=^## )", docs_text)
    blocks = []
    for section in sections:
        title, _, content = section.partition("\n")
        if title == heading:
            blocks.append(content.strip())

    if len(blocks) != 1:
        errors.append(
            f"plantillas/documentos.md: expected one '{heading}', found {len(blocks)}"
        )
        return None
    if not blocks[0]:
        errors.append(f"plantillas/documentos.md: empty section '{heading}'")
        return None
    return blocks[0]


def check_instruction_budget(errors: list[str]) -> tuple[int, int, int] | None:
    """Verify combined base instruction + export preset lengths stay <= 6200 chars."""
    instr_path = ROOT / "plantillas/instrucciones.md"
    docs_path = ROOT / "plantillas/documentos.md"
    if not instr_path.is_file() or not docs_path.is_file():
        return None

    instr_text = instr_path.read_text(encoding="utf-8")
    docs_text = docs_path.read_text(encoding="utf-8")
    return validate_instruction_templates(instr_text, docs_text, errors)


def validate_instruction_templates(
    instr_text: str, docs_text: str, errors: list[str]
) -> tuple[int, int, int] | None:
    """Validate the template inputs and measure each assembled instruction body."""

    if "\n---\n" not in instr_text:
        errors.append("plantillas/instrucciones.md: missing '\\n---\\n' separator")
        return None

    body = instr_text.split("\n---\n", 1)[1].strip()
    for token in (LANGUAGE_PLACEHOLDER, EXPORT_PLACEHOLDER):
        count = body.count(token)
        if count != 1:
            errors.append(
                f"plantillas/instrucciones.md: expected one '{token}' in body, found {count}"
            )
            return None

    chatgpt_block = _extract_platform_block(docs_text, "ChatGPT Projects", errors)
    nlm_block = _extract_platform_block(docs_text, "Google NotebookLM", errors)
    if chatgpt_block is None or nlm_block is None:
        return None

    chatgpt_total = len(body.replace(EXPORT_PLACEHOLDER, chatgpt_block, 1))
    nlm_total = len(body.replace(EXPORT_PLACEHOLDER, nlm_block, 1))

    if chatgpt_total > MAX_BASE_INSTRUCTION_CHARS:
        errors.append(
            f"plantillas/instrucciones.md: ChatGPT base length {chatgpt_total} "
            f"exceeds {MAX_BASE_INSTRUCTION_CHARS} chars"
        )
    if nlm_total > MAX_BASE_INSTRUCTION_CHARS:
        errors.append(
            f"plantillas/instrucciones.md: NotebookLM base length {nlm_total} "
            f"exceeds {MAX_BASE_INSTRUCTION_CHARS} chars"
        )

    return len(body), chatgpt_total, nlm_total


def main() -> int:
    """Run all workbench validation checks and report results."""
    errors: list[str] = []
    check_required_files(errors)

    tracked = get_tracked_files()
    for rel_path in tracked:
        text = check_text_file(rel_path, errors)
        if text is None:
            continue
        if rel_path.endswith(".md"):
            check_markdown(rel_path, text, errors)
            if rel_path == "GENERAR.md" or rel_path.startswith(SPANISH_PREFIXES):
                check_spanish_voseo(rel_path, text, errors)

    budget = check_instruction_budget(errors)

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    summary = f"Validated {len(tracked)} tracked files"
    if budget is not None:
        body_len, chatgpt_len, nlm_len = budget
        summary += (
            f" | Instruction budget: body={body_len}, "
            f"ChatGPT={chatgpt_len}/{MAX_BASE_INSTRUCTION_CHARS}, "
            f"NotebookLM={nlm_len}/{MAX_BASE_INSTRUCTION_CHARS}"
        )
    print(f"OK: {summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
