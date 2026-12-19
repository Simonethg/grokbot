"""Runs the real pre-commit hook in a temporary copy of the repository."""
import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
EMAIL = "Write to ana" + "@" + "example.com\n"


class Hook(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = os.path.join(self.tmp.name, "repo")
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", ".private-names", "__pycache__", "review"))
        self.git("init", "-q")
        self.git("add", "-A")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, env=ENV, check=True, capture_output=True)

    def write(self, rel, text):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)

    def hook(self):
        return subprocess.run(["sh", ".githooks/pre-commit"], cwd=self.root, env=ENV, capture_output=True, text=True)

    def assert_blocked(self, expected):
        result = self.hook()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(expected, result.stdout)

    def test_clean_copy_passes(self):
        result = self.hook()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_env_file_in_a_subfolder(self):
        self.write("app/.env", "A=1\n")
        self.git("add", "-f", "app/.env")
        self.assert_blocked("app/.env:0 [blocked-file]")

    def test_file_name_with_spaces(self):
        self.write("my token file.txt", "x\n")
        self.git("add", "-f", "my token file.txt")
        self.assert_blocked("my token file.txt:0 [blocked-file]")

    def test_staged_content_counts_even_if_the_file_changed_later(self):
        self.write("notes.md", "# Notes\n" + EMAIL)
        self.git("add", "notes.md")
        self.write("notes.md", "# Notes\n")
        self.assert_blocked("notes.md:2 [email]")

    def test_private_names_file(self):
        self.write(".private-names", "acmesecret\n")
        self.git("add", "-f", ".private-names")
        self.assert_blocked(".private-names must never be committed")

    def test_private_names_are_used(self):
        self.write(".private-names", "acmesecret\n")
        self.write("notes.md", "# Notes\nFor AcmeSecret\n")
        self.git("add", "notes.md")
        self.assert_blocked("notes.md:2 [private-name] ***")


if __name__ == "__main__":
    unittest.main()
