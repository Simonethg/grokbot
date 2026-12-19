"""Breaks a copy of the repository in known ways and expects the structure check to notice."""
import importlib.util
import os
import shutil
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
spec = importlib.util.spec_from_file_location("validate", os.path.join(ROOT, "scripts", "validate.py"))
validate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate)

# name, file, text to replace, replacement, expected message
BREAKS = [
    ("missing section", "presets/grants/README.md", "## Sample result", "## Other", "section is missing: Sample result"),
    ("renamed global rule", "presets/grants/bot-setup.md", "6. **Approvals.**", "6. **Optional.**", "first six global rules"),
    ("no approval limits", "presets/grants/bot-setup.md", "Never without approval", "Maybe", "does not list what needs approval"),
    ("workflow numbering", "presets/grants/workflows.md", "## 2. Qualify", "## 7. Qualify", "not numbered in sequence"),
    ("broken link", "CONTRIBUTING.md", "(SECURITY.md)", "(MISSING.md)", "broken link: MISSING.md"),
    ("broken anchor", "README.es.md", "(#-los-12-presets)", "(#nope)", "broken anchor: #nope"),
    ("missing repository path", "docs/en/guide.md", "`core/onboarding.md`", "`core/gone.md`", "path does not exist: core/gone.md"),
    ("open placeholder", "core/AGENTS.md", "[FILL: your name]", "[FILL: your name", "unfinished placeholder"),
    ("empty placeholder", "core/AGENTS.md", "[FILL: your name]", "[FILL: ]", "unfinished placeholder"),
    ("preset missing in a translation", "README.pt-BR.md", "](presets/grants/)", "](presets/)", "does not link to presets/grants/"),
    ("translation lost a step", "docs/es/guia.md", "\n6. ", "\n", "numbered steps do not match"),
    ("skill without threat model", "core/skills/approvals.md", "## Threat model", "## Notes", "section is missing: Threat model"),
    ("unclosed code block", "core/skills/approvals.md", "Approve, change or reject?\n```", "Approve, change or reject?", "never closed"),
]


class Structure(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = os.path.join(self.tmp.name, "repo")
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", ".private-names", "__pycache__", "review"))

    def test_repository_is_valid(self):
        self.assertEqual(validate.validate(self.root), [])

    def test_each_break_is_found(self):
        for name, rel, old, new, expected in BREAKS:
            with self.subTest(name):
                path = os.path.join(self.root, rel)
                with open(path, encoding="utf-8") as fh:
                    original = fh.read()
                self.assertIn(old, original)
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(original.replace(old, new))
                problems = [what for _, what in validate.validate(self.root)]
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(original)
                self.assertTrue(any(expected in p for p in problems), problems)

    def test_missing_preset_file_is_found(self):
        os.remove(os.path.join(self.root, "presets/grants/workflows.md"))
        self.assertIn(("presets/grants/workflows.md", "file is missing"), validate.validate(self.root))


if __name__ == "__main__":
    unittest.main()
