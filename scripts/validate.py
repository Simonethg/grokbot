#!/usr/bin/env python3
"""Structure check for the Grok Bot open configs repository.

Checks: required files and sections in every preset, links, anchors and repository paths,
unfinished placeholders, the same structure in every language, and required sections in
the safety skills. It does not judge the quality of the text.

Usage: python3 scripts/validate.py [root]
Exit code 0 = 0 problems, 1 = problems.
"""
import os
import re
import sys
from urllib.parse import unquote

GLOBAL_RULES = "Global rules (apply to every bot in this preset)"
README_SECTIONS = ["What it does", "Team of bots", "Open source tools, in priority order", GLOBAL_RULES,
                   "Sample result", "How to use"]
RULE_TITLES = ["USD 0 in extra APIs.", "Ranked tools with OS notes.", "Logos and brands check before publishing.",
               "Approvals CRM, full cycle.", "Security and privacy.", "Approvals."]
SKILL_SECTIONS = {
    "approvals.md": ["Threat model", "Hard limits", "Before an irreversible action", "Emergency stop", "Rollback",
                     "Audit log"],
    "spending-guard.md": ["Threat model", "Hard stops (Never)", "Emergency stop", "Audit log"],
    "vault-and-secrets.md": ["Threat model", "Hard limits", "If a secret may have leaked", "Audit log"],
}
TRANSLATIONS = [
    ["README.md", "README.es.md", "README.pt-BR.md", "README.de.md"],
    ["docs/en/guide.md", "docs/es/guia.md", "docs/pt-BR/guia.md"],
]
UNFINISHED = re.compile(r"\bTODO[:(]|\bTBD\b|\bFIXME\b|(?i:lorem ipsum)|\[FILL:\s*\]")
OPEN_FILL = re.compile(r"\[FILL(?![^\[\]\n]*\])")
REPO_PATH = re.compile(r"`((?:core|presets|docs|scripts|configurator|evals|tests)/[\w./-]+)`")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)|(?:href|src)=\"([^\"]+)\"")


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return fh.read()


def markdown_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in {".git", "node_modules", "review"})
        for name in sorted(filenames):
            if name.endswith(".md"):
                yield os.path.relpath(os.path.join(dirpath, name), root).replace(os.sep, "/")


def without_fences(text):
    """Blank out fenced code, keeping line numbers. Also tells whether a fence was left open."""
    out, fence = [], None
    for line in text.splitlines():
        m = re.match(r"\s*(`{3,}|~{3,})", line)
        if m and fence is None:
            fence = m.group(1)
            out.append("")
        elif fence is not None:
            if m and m.group(1).startswith(fence):
                fence = None
            out.append("")
        else:
            out.append(line)
    return out, fence is not None


def headings(text):
    lines, _ = without_fences(text)
    return [(len(m.group(1)), m.group(2).strip()) for m in (re.match(r"(#{1,6}) (.+)", line) for line in lines) if m]


def slugs(text):
    """Heading anchors, built the way GitHub does."""
    seen, out = {}, set()
    for _, title in headings(text):
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
        slug = "".join(c for c in title.lower() if c.isalnum() or c in " -_\ufe0f").replace(" ", "-")
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        out.add(f"{slug}-{n}" if n else slug)
    return out


def check_presets(root):
    base = os.path.join(root, "presets")
    names = sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
    if not names:
        yield "presets", "no presets found"
    for name in names:
        texts = {}
        for file in ("README.md", "bot-setup.md", "workflows.md"):
            rel = f"presets/{name}/{file}"
            if os.path.isfile(os.path.join(root, rel)):
                texts[file] = read(root, rel)
            else:
                yield rel, "file is missing"
        sections = {file: [t for level, t in headings(text) if level == 2] for file, text in texts.items()}
        for file, required in (("README.md", README_SECTIONS), ("bot-setup.md", [GLOBAL_RULES]),
                               ("workflows.md", ["Optional routines", "Example requests"])):
            for section in required if file in texts else []:
                if section not in sections[file]:
                    yield f"presets/{name}/{file}", f"section is missing: {section}"
        for file in ("README.md", "bot-setup.md"):
            m = re.search(re.escape("## " + GLOBAL_RULES) + r"\n(.*?)(?=\n## |\Z)", texts.get(file, ""), re.S)
            if m and re.findall(r"^\d+\. \*\*(.+?)\*\*", m.group(1), re.M)[:len(RULE_TITLES)] != RULE_TITLES:
                yield f"presets/{name}/{file}", "the first six global rules are missing, renamed or out of order"
        if "bot-setup.md" in texts:
            rel = f"presets/{name}/bot-setup.md"
            if not any(s.startswith("Main bot") for s in sections["bot-setup.md"]):
                yield rel, "section is missing: Main bot"
            if "All bots follow `core/AGENTS.md`" not in texts["bot-setup.md"]:
                yield rel, "does not say that all bots follow core/AGENTS.md"
            if "Never without approval" not in texts["bot-setup.md"]:
                yield rel, "does not list what needs approval (Never without approval)"
        if "workflows.md" in texts:
            numbers = [int(m.group(1)) for m in (re.match(r"(\d+)\. ", s) for s in sections["workflows.md"]) if m]
            if not numbers or numbers != list(range(numbers[0], numbers[0] + len(numbers))):
                yield f"presets/{name}/workflows.md", "workflows are not numbered in sequence"
        for readme in TRANSLATIONS[0]:
            if os.path.isfile(os.path.join(root, readme)) and f"](presets/{name}/)" not in read(root, readme):
                yield readme, f"does not link to presets/{name}/"


def check_markdown(root):
    cache = {}
    for rel in markdown_files(root):
        text = read(root, rel)
        lines, open_fence = without_fences(text)
        if open_fence:
            yield rel, "a code block is never closed"
        if not rel.startswith(".github/") and sum(level == 1 for level, _ in headings(text)) != 1:
            yield rel, "must have exactly one main title"
        for n, line in enumerate(text.splitlines(), 1):
            m = UNFINISHED.search(line) or OPEN_FILL.search(line)
            if m:
                yield f"{rel}:{n}", f"unfinished placeholder: {m.group(0)}"
        for n, line in enumerate(lines, 1):
            if "{{" in line:
                yield f"{rel}:{n}", "unfinished placeholder: {{"
            for path in REPO_PATH.findall(line):
                if not os.path.exists(os.path.join(root, path)):
                    yield f"{rel}:{n}", f"path does not exist: {path}"
            for pair in LINK.findall(re.sub(r"`[^`]*`", "", line)):
                target = pair[0] or pair[1]
                if re.match(r"[a-z][a-z0-9+.-]*:", target):
                    continue
                path, _, anchor = target.partition("#")
                dest = os.path.normpath(os.path.join(os.path.dirname(rel), unquote(path))) if path else rel
                if dest.startswith("..") or not os.path.exists(os.path.join(root, dest)):
                    yield f"{rel}:{n}", f"broken link: {target}"
                elif anchor and dest.endswith(".md"):
                    if dest not in cache:
                        cache[dest] = slugs(read(root, dest))
                    if unquote(anchor) not in cache[dest]:
                        yield f"{rel}:{n}", f"broken anchor: {target}"


def shape(text):
    """What must match between translations. Wording is for a person to review."""
    lines, _ = without_fences(text)
    body = "\n".join(lines)
    links = {a or b for a, b in LINK.findall(body)}
    return {
        "heading levels": [level for level, _ in headings(text)],
        "images": len(re.findall(r"<img |!\[", body)),
        "table rows": len(re.findall(r"^\|", body, re.M)),
        "numbered steps": len(re.findall(r"^\d+\. ", body, re.M)),
        "bullets": len(re.findall(r"^- ", body, re.M)),
        "notes": len(re.findall(r"^> ", body, re.M)),
        "web and preset links": sorted(x for x in links if x.startswith(("http", "presets/"))),
    }


def check_translations(root):
    for source, *others in TRANSLATIONS:
        missing = [rel for rel in (source, *others) if not os.path.isfile(os.path.join(root, rel))]
        for rel in missing:
            yield rel, "file is missing"
        if source in missing:
            continue
        expected = shape(read(root, source))
        for rel in others:
            if rel not in missing:
                found = shape(read(root, rel))
                for key in expected:
                    if expected[key] != found[key]:
                        yield rel, f"{key} do not match {source}"


def check_skills(root):
    for name, required in SKILL_SECTIONS.items():
        rel = f"core/skills/{name}"
        if not os.path.isfile(os.path.join(root, rel)):
            yield rel, "file is missing"
            continue
        found = [title for _, title in headings(read(root, rel))]
        for section in required:
            if section not in found:
                yield rel, f"section is missing: {section}"


def validate(root):
    return [p for check in (check_presets, check_markdown, check_translations, check_skills) for p in check(root)]


def main(argv):
    root = os.path.abspath(argv[1] if len(argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    problems = validate(root)
    for where, what in problems:
        print(f"  {where}: {what}")
    print(f"Markdown files checked: {sum(1 for _ in markdown_files(root))}. Problems: {len(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
