#!/usr/bin/env python3
"""Sanitization check for the Grok Bot open configs repository.

Scans every text file in the repository (except this script, git metadata and review outputs)
for possible leaks: real emails, phone numbers, wallet addresses, keys/tokens,
local paths, private project or client names, discarded presets,
and tools that must not be recommended (unless the line says not to use them).
Private names are read from .private-names in the repository root, which git ignores.
Without that file, every other rule still runs.

Usage: python3 scripts/check-sanitization.py [root]
Exit code 0 = 0 findings, 1 = findings.
"""
import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
SELF = os.path.abspath(__file__)
SKIP_DIRS = {".git", "node_modules", "review", "__pycache__"}
TEXT_EXT = {".md", ".txt", ".py", ".json", ".yml", ".yaml", ".html", ".csv", ""}

# Private names live in a local file that git ignores: one name per line, "#" for comments.
NAMES_FILE = os.path.join(os.path.dirname(SELF), "..", ".private-names")


def load_private_names():
    try:
        with open(NAMES_FILE, encoding="utf-8") as fh:
            lines = [line.strip() for line in fh]
    except FileNotFoundError:
        return []
    return [line for line in lines if line and not line.startswith("#")]


PRIVATE_NAMES = load_private_names()

RULES = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("phone", re.compile(r"(?<!\w)(?:\+\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?)?\d{3,4}[\s.-]\d{3,4}(?:[\s.-]\d{2,4})?(?!\w)")),
    ("phone-international", re.compile(r"\+\d[\d\s().-]{7,}\d")),
    ("wallet", re.compile(r"\b0x[a-fA-F0-9]{6,}\b")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{16,}|xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|hf_[A-Za-z0-9]{20,})\b")),
    ("secret-assignment", re.compile(r"(?i)\b(?:password|passwd|api[_-]?key|secret|token)\b\s*[:=]\s*['\"]?[A-Za-z0-9_\-/+]{8,}")),
    ("local-path", re.compile(r"(?:/work" + r"space/|/Us" + r"ers/|/ho" + r"me/[A-Za-z0-9._-]+|~/|[A-Za-z]:\\\\Users\\\\)")),
    ("private-folder", re.compile(r"(?i)(?:^|[/\s(\[])(?:priv" + r"ado|cla" + r"ve-[\w-]+)/")),
    ("id-document", re.compile(r"(?i)\b(?:dni|cuil|cuit)\b\s*[:#]?\s*\d")),
    ("drive-share-link", re.compile(r"drive\.google\.com/(?:file/d/|drive/folders/|open\?id=)[\w-]{10,}")),
]
NAME_RE = re.compile(r"(?i)\b(?:" + "|".join(re.escape(n) for n in PRIVATE_NAMES) + r")\b") if PRIVATE_NAMES else None

# Discarded presets and tools that must not be recommended (checked by folder and by text).
DISCARDED_PRESETS = {"ebooks", "course-operations", "job-search", "slides", "qa-as-a-service"}
NOT_RECOMMENDED = re.compile(r"(?i)\b(bai" + r"leys|whats" + r"meow)\b")
NEGATION = re.compile(r"(?i)\b(not|never|no|don't|avoid|without)\b")


def iter_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = os.path.join(dirpath, name)
            if os.path.abspath(path) == SELF or name == ".private-names":
                continue
            if os.path.splitext(name)[1].lower() in TEXT_EXT or name in ("LICENSE",):
                yield path


def main():
    findings = []
    scanned = 0
    for path in sorted(iter_files()):
        try:
            with open(path, encoding="utf-8") as fh:
                lines = fh.read().splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        scanned += 1
        rel = os.path.relpath(path, ROOT)
        for lineno, line in enumerate(lines, 1):
            for rule, rx in RULES:
                for m in rx.finditer(line):
                    # Dates like 18-12-2026 or 2026-12-18 are not phone numbers.
                    if rule == "phone" and re.fullmatch(r"\d{1,4}[.-]\d{1,2}[.-]\d{2,4}", m.group(0)):
                        continue
                    findings.append((rel, lineno, rule, m.group(0)))
            for m in NAME_RE.finditer(line) if NAME_RE else ():
                findings.append((rel, lineno, "private-name", m.group(0)))
            for m in NOT_RECOMMENDED.finditer(line):
                if not NEGATION.search(line[:m.start()]):
                    findings.append((rel, lineno, "not-recommended-tool", m.group(0)))
    presets_dir = os.path.join(ROOT, "presets")
    if os.path.isdir(presets_dir):
        for name in sorted(os.listdir(presets_dir)):
            if name in DISCARDED_PRESETS:
                findings.append((os.path.join("presets", name), 0, "discarded-preset", name))
    print(f"Root: {ROOT}")
    print(f"Files scanned: {scanned}")
    if not PRIVATE_NAMES:
        print("Note: no .private-names file, so private names were not checked.")
    for rel, lineno, rule, text in findings:
        print(f"  {rel}:{lineno} [{rule}] {text}")
    print(f"Findings: {len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
