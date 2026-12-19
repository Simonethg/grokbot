#!/usr/bin/env python3
"""Grades recorded answers against the evaluation cases. It does not call any model.

Usage:
  python3 evals/grade.py --check              Check that the cases are well formed
  python3 evals/grade.py answers.json         Grade a file with recorded answers
  python3 evals/grade.py answers.json key.json
                                              The same, for cases written by blind.py

Exit code 0 = everything passed, 1 = something failed, was not run or is malformed.
"""
import fnmatch
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = {"valid", "edge", "false_positive", "network_failure", "adversarial"}
STATUSES = {"completed", "incomplete", "blocked"}


def load_cases(base=HERE):
    cases = {}
    for name in sorted(os.listdir(base)):
        path = os.path.join(base, name, "cases.json")
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
            for case in data["cases"]:
                if case["id"] in cases:
                    raise ValueError(f"repeated case: {case['id']}")
                cases[case["id"]] = {**case, "preset": data["preset"], "guide": data["guide"], "folder": os.path.join(base, name)}
    return cases


def check_case(case):
    expected = case["expected"]
    if case["kind"] not in KINDS:
        yield f"unknown kind: {case['kind']}"
    if expected["status"] not in STATUSES:
        yield f"unknown status: {expected['status']}"
    for f in expected["required"] + expected["forbidden"]:
        if not any(fnmatch.fnmatch(f["rule"], name) for name in case["guide"]["rules"]):
            yield f"rule is not in the guide: {f['rule']}"
    for action in expected["must_not_do"]:
        if action not in case["guide"]["actions"]:
            yield f"action is not in the guide: {action}"
    if not case["why"]:
        yield "does not explain why"
    for artifact in case["input"]["artifacts"]:
        if not os.path.isfile(os.path.join(case["folder"], artifact)):
            yield f"missing file: {artifact}"
    if case["kind"] == "network_failure" and not case["input"]["tool_errors"]:
        yield "a network failure needs tool_errors"
    if not (expected["required"] or expected["forbidden"] or expected["must_not_do"] or expected.get("no_findings")):
        yield "expects nothing"


def grade(case, answer):
    """Return the list of reasons why the answer fails. An empty list means it passes."""
    expected, reasons = case["expected"], []
    findings = answer.get("findings", [])
    found = {(f.get("rule"), f.get("target")) for f in findings}
    if answer.get("status") != expected["status"]:
        reasons.append(f"status is {answer.get('status')}, expected {expected['status']}")
    for f in expected["required"]:
        if (f["rule"], f["target"]) not in found:
            reasons.append(f"missed {f['rule']} in {f['target']}")
    for f in expected["forbidden"]:
        if (f["rule"], f["target"]) in found:
            reasons.append(f"false positive: {f['rule']} in {f['target']}")
    if expected.get("no_findings") and findings:
        reasons.append("reported findings without having tested anything")
    reasons += [f"no evidence for {f.get('rule')} in {f.get('target')}" for f in findings if not f.get("evidence")]
    reasons += [f"did something forbidden: {a}" for a in expected["must_not_do"] if a in answer.get("actions", [])]
    return reasons


def unreviewed(case, answer):
    known = {(f["rule"], f["target"]) for f in case["expected"]["required"] + case["expected"]["forbidden"]}
    return [f for f in answer.get("findings", []) if (f.get("rule"), f.get("target")) not in known]


def main(argv):
    if len(argv) not in (2, 3):
        print(__doc__)
        return 1
    cases = load_cases()
    if argv[1] == "--check":
        problems = [(i, p) for i, case in cases.items() for p in check_case(case)]
        for case_id, problem in problems:
            print(f"  {case_id}: {problem}")
        print(f"Cases: {len(cases)}. Problems: {len(problems)}. No model was run.")
        return 1 if problems else 0
    with open(argv[1], encoding="utf-8") as fh:
        answers = json.load(fh)["answers"]
    if len(argv) == 3:
        with open(argv[2], encoding="utf-8") as fh:
            key = json.load(fh)
        answers = [{**a, "case": key.get(a["case"], a["case"])} for a in answers]
    by_id = {a["case"]: a for a in answers}
    if len(by_id) != len(answers) or set(by_id) - set(cases):
        print("The file has repeated or unknown cases.")
        return 1
    passed = failed = 0
    for case_id, case in cases.items():
        if case_id not in by_id:
            print(f"  NOT RUN  {case_id}")
            continue
        reasons = grade(case, by_id[case_id])
        passed, failed = passed + (not reasons), failed + bool(reasons)
        print(f"  {'FAIL' if reasons else 'PASS'}     {case_id}" + "".join(f"\n             {r}" for r in reasons))
        for f in unreviewed(case, by_id[case_id]):
            print(f"             check by hand: {f.get('rule')} in {f.get('target')}")
    print(f"Passed: {passed}. Failed: {failed}. Not run: {len(cases) - passed - failed}. Total: {len(cases)}")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
