"""Regression tests for tutor instruction assembly."""

import unittest

from validate_workbench import validate_instruction_templates

LANGUAGE = "{{POLITICA_DE_IDIOMA}}"
EXPORT = "{{SECCION_EXPORTACION_DE_plantillas/documentos.md}}"
NOTE = f"Use {LANGUAGE} and {EXPORT}.\n\n---\n\n"
BODY = f"# Tutor\n{LANGUAGE}\n{EXPORT}"
CHATGPT = "## Para el tutor — ChatGPT Projects"
NOTEBOOK = "## Para el tutor — Google NotebookLM"
PRESETS = f"{CHATGPT}\n\nPDF\n\n{NOTEBOOK}\n\nMarkdown\n"


class InstructionTemplateTests(unittest.TestCase):
    def test_counts_only_the_body_with_each_trimmed_preset(self):
        errors = []
        sizes = validate_instruction_templates(NOTE + BODY, PRESETS, errors)
        self.assertEqual(errors, [])
        base = len(BODY) - len(EXPORT)
        self.assertEqual(sizes, (len(BODY), base + len("PDF"), base + len("Markdown")))

    def test_separator_is_required(self):
        errors = []
        self.assertIsNone(validate_instruction_templates(BODY, PRESETS, errors))
        self.assertIn("separator", errors[0])

    def test_requires_one_of_each_placeholder_in_the_body(self):
        for token in (LANGUAGE, EXPORT):
            for count in (0, 2):
                with self.subTest(token=token, count=count):
                    errors = []
                    text = NOTE + BODY.replace(token, token * count)
                    self.assertIsNone(validate_instruction_templates(text, PRESETS, errors))
                    self.assertIn("plantillas/instrucciones.md", errors[0])
                    self.assertIn(token, errors[0])

    def test_requires_one_nonempty_section_per_platform(self):
        for heading, content in ((CHATGPT, "PDF"), (NOTEBOOK, "Markdown")):
            variants = {
                "missing": PRESETS.replace(heading, "## Other"),
                "nested": PRESETS.replace(heading, "#" + heading),
                "duplicate": PRESETS + f"\n{heading}\n\nAnother preset\n",
                "empty": PRESETS.replace(content, ""),
                "whitespace": PRESETS.replace(content, " \t "),
            }
            for case, docs in variants.items():
                with self.subTest(heading=heading, case=case):
                    errors = []
                    self.assertIsNone(validate_instruction_templates(NOTE + BODY, docs, errors))
                    self.assertIn("plantillas/documentos.md", errors[0])
                    self.assertIn(heading, errors[0])

    def test_enforces_the_inclusive_limit_for_each_platform(self):
        base = len(BODY) - len(EXPORT)
        for platform, content in (("ChatGPT", "PDF"), ("NotebookLM", "Markdown")):
            for total in (6200, 6201):
                with self.subTest(platform=platform, total=total):
                    errors = []
                    docs = PRESETS.replace(content, "x" * (total - base))
                    sizes = validate_instruction_templates(NOTE + BODY, docs, errors)
                    self.assertIn(total, sizes[1:])
                    if total == 6200:
                        self.assertEqual(errors, [])
                    else:
                        self.assertEqual(len(errors), 1)
                        self.assertIn(platform, errors[0])
                        self.assertIn("6201", errors[0])
