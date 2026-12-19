"""Runs the sanitization check against a corpus of fake leaks and clean text."""
import importlib.util
import json
import os
import random
import string
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPT = os.path.join(ROOT, "scripts", "check-sanitization.py")
spec = importlib.util.spec_from_file_location("check_sanitization", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

with open(os.path.join(ROOT, "tests", "fixtures", "sanitization", "cases.json"), encoding="utf-8") as fh:
    CORPUS = json.load(fh)


def build(case):
    """Join the parts. The same case always gives the same text."""
    rng = random.Random(case["id"])
    # No 0, O, I or l, so the result is also valid base58. Always mixes upper case, lower case and digits.
    letters = [c for c in string.ascii_letters + string.digits if c not in "0OIl"]
    out = []
    for part in case["parts"]:
        if isinstance(part, dict):
            part = "aB3" + "".join(rng.choice(letters) for _ in range(part["random"] - 3))
        out.append(part)
    return "".join(out)


def write(root, case):
    path = os.path.join(root, case["file"])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding=case.get("encoding", "utf-8")) as fh:
        fh.write(build(case) + "\n")
    if "private_names" in case:
        with open(os.path.join(root, ".private-names"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(["# comment", *case["private_names"]]) + "\n")


class Corpus(unittest.TestCase):
    def test_leaks_are_found(self):
        for case in CORPUS["positive"]:
            with self.subTest(case["id"]), tempfile.TemporaryDirectory() as root:
                write(root, case)
                self.assertIn(case["rule"], {rule for _, _, rule, _ in check.scan(root)[0]})

    def test_clean_text_passes(self):
        for case in CORPUS["negative"]:
            with self.subTest(case["id"]), tempfile.TemporaryDirectory() as root:
                write(root, case)
                self.assertEqual(check.scan(root)[0], [])

    def test_every_rule_has_a_leak_case(self):
        covered = {case["rule"] for case in CORPUS["positive"]}
        missing = {rule for rule, _ in check.RULES} - covered
        # "private-folder" looks for mentions of those folders; "blocked-file" covers the folders themselves.
        self.assertEqual(missing - {"private-folder"}, set())


class CommandLine(unittest.TestCase):
    def run_script(self, root):
        return subprocess.run([sys.executable, SCRIPT, root], capture_output=True, text=True)

    def test_output_never_shows_the_secret(self):
        for case in CORPUS["positive"]:
            if case["rule"] in check.SHOWN_IN_FULL or "private_names" in case:
                continue
            with self.subTest(case["id"]), tempfile.TemporaryDirectory() as root:
                write(root, case)
                result = self.run_script(root)
                self.assertEqual(result.returncode, 1)
                for _, _, _, text in check.scan(root)[0]:
                    self.assertNotIn(text, result.stdout)

    def test_private_name_is_hidden(self):
        case = next(c for c in CORPUS["positive"] if c["id"] == "private-name")
        with tempfile.TemporaryDirectory() as root:
            write(root, case)
            result = self.run_script(root)
            self.assertEqual(result.returncode, 1)
            self.assertNotIn("acmesecret", result.stdout.lower())

    def test_clean_folder_exits_with_zero(self):
        with tempfile.TemporaryDirectory() as root:
            write(root, CORPUS["negative"][0])
            self.assertEqual(self.run_script(root).returncode, 0)


class Git(unittest.TestCase):
    def git(self, root, *args):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        subprocess.run(["git", "-C", root, *args], check=True, capture_output=True, env=env)

    def test_ignored_files_are_skipped_and_new_files_are_not(self):
        leak = next(c for c in CORPUS["positive"] if c["id"] == "github")
        with tempfile.TemporaryDirectory() as root:
            self.git(root, "init", "-q")
            with open(os.path.join(root, ".gitignore"), "w", encoding="utf-8") as fh:
                fh.write("local.md\n")
            write(root, {**leak, "file": "local.md"})
            self.assertEqual(check.scan(root)[0], [])
            write(root, {**leak, "file": "new.md"})
            self.assertEqual([f[0] for f in check.scan(root)[0]], ["new.md"])


if __name__ == "__main__":
    unittest.main()
