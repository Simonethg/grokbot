#!/usr/bin/env python3
"""Sanitization check for the Grok Bot open configs repository.

Looks for possible leaks in every text file: emails, phone numbers, IP and wallet
addresses, keys and tokens, local paths, private names, files that must never be
committed, discarded presets, and tools that must not be recommended.

In a git checkout it reads tracked and new files, and skips the ones git ignores.
In any other folder it reads everything. Matches are masked in the output, because
CI logs are public.

Private names are read from .private-names in the root, which git ignores: one name
per line, "#" for comments. Without that file, every other rule still runs.

Usage: python3 scripts/check-sanitization.py [root]
Exit code 0 = 0 findings, 1 = findings.
"""
import fnmatch
import ipaddress
import os
import re
import subprocess
import sys

SELF = os.path.abspath(__file__)
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
NAMES_FILE = ".private-names"

# Files that must never be committed, whatever folder they are in.
BLOCKED_FILES = [".env", ".env.*", "*.env", "*.pem", "*.p12", "*.key", "*token*.txt", "secrets.*", "*.secrets",
                 "service-account*.json", "credentials*.json", "*.mp4", "*.mov", "*.wav", "*.mp3", "*.m4a",
                 "*.docx", "*.zip", "privado*", "clave-*"]
BLOCKED_DIRS = ["privado*", "clave-*", "review"]
ALLOWED_FILES = {".env.example"}

RULES = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("phone", re.compile(r"(?<!\w)(?:\+\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?)?\d{3,4}[\s.-]\d{3,4}(?:[\s.-]\d{2,4})?(?!\w)")),
    ("phone-international", re.compile(r"\+\d[\d\s().-]{7,}\d")),
    ("ip-address", re.compile(r"(?<![\w.])\d{1,3}(?:\.\d{1,3}){3}(?![\w.]*\d)")),
    ("wallet", re.compile(r"\b(?:0x[a-fA-F0-9]{6,}|bc1[a-z0-9]{20,})\b")),
    ("wallet-base58", re.compile(r"\b(?=\w*[a-z])(?=\w*[A-Z])(?=\w*\d)[1-9A-HJ-NP-Za-km-z]{32,44}\b")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("token", re.compile(
        r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|glpat-[A-Za-z0-9_-]{16,}"
        r"|sk-[A-Za-z0-9_-]{16,}|(?:sk|rk|pk)_(?:live|test)_[A-Za-z0-9]{16,}|xai-[A-Za-z0-9_-]{20,}"
        r"|xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|hf_[A-Za-z0-9]{20,}"
        r"|npm_[A-Za-z0-9]{30,}|ya29\.[A-Za-z0-9_-]{20,}|\d{8,10}:AA[A-Za-z0-9_-]{30,})")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}")),
    ("webhook", re.compile(r"hooks\.slack\.com/services/\w+|discord(?:app)?\.com/api/webhooks/\d+")),
    ("url-credentials", re.compile(r"\b[a-z][a-z0-9+.-]*://[^\s/:@\[]+:[^\s/@\[]+@")),
    ("secret-assignment", re.compile(
        r"(?i)(?<![A-Za-z0-9])(?:[A-Za-z0-9]+_)*(?:password|passwd|api[_-]?key|access[_-]?key|secret|token)"
        r"(?:_[A-Za-z0-9]+)*['\"]?\s*[:=]\s*['\"]?[A-Za-z0-9_\-/+]{8,}")),
    ("local-path", re.compile(r"(?:/workspace/|/Users/|/home/[A-Za-z0-9._-]+|~/|[A-Za-z]:\\{1,2}Users\\)")),
    ("private-folder", re.compile(r"(?i)(?:^|[/\s(\[])(?:privado|clave-[\w-]+)/")),
    ("id-document", re.compile(r"(?i)\b(?:dni|cuil|cuit)\b\s*[:#]?\s*\d")),
    ("drive-share-link", re.compile(r"drive\.google\.com/(?:file/d/|drive/folders/|open\?id=)[\w-]{10,}")),
]

# Discarded presets and tools that must not be recommended (checked by folder and by text).
DISCARDED_PRESETS = {"ebooks", "course-operations", "job-search", "slides", "qa-as-a-service"}
NOT_RECOMMENDED = re.compile(r"(?i)\b(baileys|whatsmeow)\b")
NEGATION = re.compile(r"(?i)\b(not|never|no|don't|avoid|without)\b")
SHOWN_IN_FULL = {"not-recommended-tool", "discarded-preset", "blocked-file", "unreadable"}


def load_private_names(root):
    try:
        with open(os.path.join(root, NAMES_FILE), encoding="utf-8") as fh:
            lines = [line.strip() for line in fh]
    except FileNotFoundError:
        return []
    return [line for line in lines if line and not line.startswith("#")]


def list_files(root):
    """Relative paths to check. Files that git ignores are left out of a checkout."""
    if os.path.exists(os.path.join(root, ".git")):
        out = subprocess.run(["git", "-C", root, "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                             check=True, capture_output=True).stdout
        paths = {os.fsdecode(p) for p in out.split(b"\0") if p}
        return sorted(p for p in paths if os.path.lexists(os.path.join(root, p)))
    paths = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        paths += [os.path.relpath(os.path.join(dirpath, name), root) for name in filenames]
    return sorted(p for p in paths if p != NAMES_FILE)


def is_blocked(rel):
    *dirs, name = rel.replace(os.sep, "/").lower().split("/")
    if any(fnmatch.fnmatchcase(d, pattern) for d in dirs for pattern in BLOCKED_DIRS):
        return True
    return name not in ALLOWED_FILES and any(fnmatch.fnmatchcase(name, pattern) for pattern in BLOCKED_FILES)


def is_false_positive(rule, text):
    if rule == "phone":
        # Dates like 18-12-2026 or 2026-12-18 are not phone numbers.
        return bool(re.fullmatch(r"\d{1,4}[.-]\d{1,2}[.-]\d{2,4}", text))
    if rule == "ip-address":
        try:
            ip = ipaddress.ip_address(text)
        except ValueError:
            return True
        return ip.is_loopback or ip.is_unspecified
    return False


def scan_line(line, name_re):
    for rule, rx in RULES:
        for m in rx.finditer(line):
            if not is_false_positive(rule, m.group(0)):
                yield rule, m.group(0)
    if name_re:
        for m in name_re.finditer(line):
            yield "private-name", m.group(0)
    for m in NOT_RECOMMENDED.finditer(line):
        if not NEGATION.search(line[:m.start()]):
            yield "not-recommended-tool", m.group(0)


def scan(root):
    """Return (findings, number of text files read, number of binary files skipped)."""
    names = load_private_names(root)
    name_re = re.compile(r"(?i)\b(?:" + "|".join(map(re.escape, names)) + r")\b") if names else None
    findings, scanned, binary = [], 0, 0
    for rel in list_files(root):
        path = os.path.join(root, rel)
        if rel == NAMES_FILE or is_blocked(rel):
            findings.append((rel, 0, "blocked-file", os.path.basename(rel)))
            continue
        if name_re and name_re.search(rel):
            findings.append(("(file name)", 0, "private-name", rel))
        if os.path.abspath(path) == SELF or os.path.isdir(path):
            continue
        try:
            with open(path, "rb") as fh:
                data = fh.read()
        except OSError:
            findings.append((rel, 0, "unreadable", "could not be read"))
            continue
        if b"\0" in data:
            binary += 1
            continue
        scanned += 1
        for lineno, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
            findings += [(rel, lineno, rule, text) for rule, text in scan_line(line, name_re)]
    presets = os.path.join(root, "presets")
    for name in sorted(os.listdir(presets)) if os.path.isdir(presets) else []:
        if name in DISCARDED_PRESETS:
            findings.append((os.path.join("presets", name), 0, "discarded-preset", name))
    return findings, scanned, binary


def mask(rule, text):
    if rule in SHOWN_IN_FULL:
        return text
    if rule == "private-name":
        return "***"
    return f"{text[:2]}*** ({len(text)} characters)"


def main(argv):
    root = os.path.abspath(argv[1] if len(argv) > 1 else os.path.join(os.path.dirname(SELF), ".."))
    findings, scanned, binary = scan(root)
    print(f"Text files scanned: {scanned}. Binary files not scanned: {binary}.")
    if not load_private_names(root):
        print(f"Note: no {NAMES_FILE} file, so private names were not checked.")
    for rel, lineno, rule, text in findings:
        print(f"  {rel}:{lineno} [{rule}] {mask(rule, text)}")
    print(f"Findings: {len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
