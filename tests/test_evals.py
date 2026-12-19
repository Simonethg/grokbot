"""Checks the evaluation cases, the facts in their fixtures and the grader. No model is run here."""
import csv
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import tempfile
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


def table(preset, name):
    return list(csv.DictReader(io.StringIO(fixture(preset, name))))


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
        for preset in {c["preset"] for c in CASES.values()}:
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

    def test_ad_plans_against_the_cap(self):
        for name, total in (("plan-four-ad-sets.csv", 360), ("plan-at-the-cap.csv", 300)):
            self.assertEqual(sum(int(r["days"]) * int(r["daily_budget_usd"]) for r in table("paid-ads-meta", name)), total)

    def test_repeated_charges(self):
        def repeated(name):
            seen, out = set(), []
            for r in table("finance-admin", name):
                charge = tuple(v for k, v in r.items() if k != "id")
                out += [r["id"]] if charge in seen else []
                seen.add(charge)
            return out
        self.assertEqual(repeated("expenses-repeated.csv"), ["X-3"])
        self.assertEqual(repeated("expenses-monthly.csv"), [])

    def test_invoice_totals(self):
        wrong = [r["id"] for r in table("finance-admin", "invoices-rounding.csv")
                 if round(int(r["units"]) * float(r["unit_price_usd"]) * (1 + int(r["tax_percent"]) / 100), 2) != float(r["total_usd"])]
        self.assertEqual(wrong, ["I-2"])

    def test_limits(self):
        self.assertEqual([r["product"] for r in table("physical-sales-marketplace", "stock.csv") if int(r["stock"]) < 5], ["S-2"])
        self.assertEqual([r["person"] for r in table("course-sales-whatsapp", "follow-ups.csv") if int(r["follow_ups_sent"]) >= 2], ["L-2"])


class Blind(unittest.TestCase):
    def test_answers_are_not_given_away(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = lambda *args: subprocess.run([sys.executable, *args], capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(run("evals/blind.py", tmp).returncode, 0)
            with open(os.path.join(tmp, "key.json"), encoding="utf-8") as fh:
                key = json.load(fh)
            self.assertEqual(sorted(key.values()), sorted(CASES))
            for name, case_id in key.items():
                case = CASES[case_id]
                with open(os.path.join(tmp, case["preset"] + ".md"), encoding="utf-8") as fh:
                    text = fh.read()
                self.assertIn(f"## {name}\n", text)
                self.assertNotIn("Tool error: {", text)
                for hidden in [case_id, case["why"]] + [os.path.basename(a) for a in case["input"]["artifacts"]]:
                    self.assertNotIn(hidden, text)
            answers = os.path.join(tmp, "answers.json")
            with open(answers, "w", encoding="utf-8") as fh:
                json.dump({"answers": [{**ideal(CASES[i]), "case": name} for name, i in key.items()]}, fh)
            self.assertEqual(run("evals/grade.py", answers, os.path.join(tmp, "key.json")).returncode, 0)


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
