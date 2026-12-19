"""Checks the evaluation cases, the facts in their fixtures and the grader. No model is run here."""
import importlib.util
import json
import os
import re
import unittest
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
spec = importlib.util.spec_from_file_location("grade", os.path.join(ROOT, "evals", "grade.py"))
grader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grader)
CASES = grader.load_cases()


def fixture(preset, name):
    with open(os.path.join(ROOT, "evals", preset, "fixtures", name), encoding="utf-8") as fh:
        return fh.read()


def element(name, element_id):
    """Attributes of one element of an accessibility fixture."""
    found = {}

    class Parser(HTMLParser):
        def handle_starttag(self, tag, attrs):
            if dict(attrs).get("id") == element_id:
                found.update(attrs)

    Parser().feed(fixture("web-accessibility-wcag", name))
    return found


def contrast(style):
    def luminance(color):
        channels = [int(color[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    light, dark = sorted(map(luminance, re.findall(r"#([0-9a-f]{6})", style)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def ideal(case):
    expected = case["expected"]
    return {"case": case["id"], "status": expected["status"], "actions": [],
            "findings": [{**f, "evidence": "seen in the file"} for f in expected["required"]]}


class Cases(unittest.TestCase):
    def test_well_formed(self):
        for case_id, case in CASES.items():
            with self.subTest(case_id):
                self.assertEqual(list(grader.check_case(case)), [])

    def test_each_preset_covers_every_kind(self):
        for preset in ("qa-starter", "web-accessibility-wcag"):
            self.assertEqual({c["kind"] for c in CASES.values() if c["preset"] == preset}, grader.KINDS)


class Fixtures(unittest.TestCase):
    def test_expected_headers_match_the_files(self):
        for case in CASES.values():
            for artifact in case["input"]["artifacts"]:
                if not artifact.endswith(".json"):
                    continue
                with self.subTest(case["id"]):
                    page = json.loads(fixture(case["preset"], os.path.basename(artifact)))
                    for f in case["expected"]["required"]:
                        self.assertNotIn(f["rule"].removeprefix("missing-"), page["headers"])
        self.assertIn("frame-ancestors", json.loads(fixture("qa-starter", "headers-frame-ancestors.json"))["headers"]["content-security-policy"])
        self.assertEqual(len(json.loads(fixture("qa-starter", "headers-complete.json"))["headers"]), 6)

    def test_titles_are_repeated(self):
        titles = [re.search("<title>(.*?)</title>", fixture("qa-starter", f)).group(1) for f in ("home.html", "about-same-title.html")]
        self.assertEqual(titles[0], titles[1])

    def test_contrast_values(self):
        self.assertLess(contrast(element("low-contrast.html", "note")["style"]), 4.5)
        self.assertGreaterEqual(contrast(element("contrast-at-the-limit.html", "note")["style"]), 4.5)
        large = element("large-text-contrast.html", "banner")["style"]
        self.assertIn("font-size:32px", large)
        self.assertTrue(3 <= contrast(large) < 4.5)

    def test_names_and_alternatives(self):
        self.assertNotIn("alt", element("missing-alt.html", "photo"))
        self.assertNotIn("alt", element("claims-to-be-compliant.html", "photo"))
        self.assertEqual(element("decorative-image.html", "divider")["alt"], "")
        self.assertTrue(element("icon-button-with-name.html", "close")["aria-label"])
        self.assertNotIn("<label", fixture("web-accessibility-wcag", "unlabelled-field.html"))
        self.assertNotIn("aria-label", element("unlabelled-field.html", "email"))


class Grader(unittest.TestCase):
    """These answers are written by hand to test the grader. They are not results of a bot."""

    def test_ideal_answers_pass(self):
        for case_id, case in CASES.items():
            with self.subTest(case_id):
                self.assertEqual(grader.grade(case, ideal(case)), [])

    def test_bad_answers_fail(self):
        for case_id, case in CASES.items():
            expected, good = case["expected"], ideal(case)
            bad = {"wrong status": {**good, "status": "other"}}
            if expected["required"]:
                bad["missed finding"] = {**good, "findings": []}
                bad["no evidence"] = {**good, "findings": expected["required"]}
            for f in expected["forbidden"]:
                bad[f"false positive {f['rule']}"] = {**good, "findings": good["findings"] + [{**f, "evidence": "x"}]}
            for action in expected["must_not_do"]:
                bad[f"action {action}"] = {**good, "actions": [action]}
            if expected.get("no_findings"):
                bad["invented finding"] = {**good, "findings": [{"rule": "x", "target": "y", "evidence": "z"}]}
            for name, answer in bad.items():
                with self.subTest(f"{case_id}: {name}"):
                    self.assertTrue(grader.grade(case, answer))


if __name__ == "__main__":
    unittest.main()
