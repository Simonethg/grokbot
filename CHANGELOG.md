# Changelog

Changes that matter to the people who use these files. Versions follow the rules in [docs/releasing.md](docs/releasing.md).

## Unreleased

### Added

- README in Spanish, Portuguese and German, with screenshots in each language.
- Threat model, hard limits and audit log in the approvals, spending and secrets skills. Emergency stop in approvals and spending, and rollback steps in approvals.
- **STOP ALL** rule in `core/AGENTS.md`.
- Structure check, tests with fake leaks, `Makefile` and CI.
- Evaluation cases for `qa-starter` and `web-accessibility-wcag`, with a first trial in [evals/README.md](evals/README.md).
- Templates for issues and pull requests, release checklist, and a place to record measured results.

### Changed

- **The spending cap starts at 0 USD.** Paid actions stay blocked until you change it. If your bots already pay for something, set your cap in `core/AGENTS.md` and `core/skills/spending-guard.md`.
- **Approvals expire.** They last 24 hours unless you choose another time, and cover one action.
- An "Approved" status in the CRM is a record. Actions that cannot be undone also need your OK in the chat or on an approval card.
- The research preset is called "Research, reports & papers" in all its files.

### Fixed

- The sanitization check missed several types of keys, skipped many file types and printed the secret it found.
- The pre-commit hook could miss files in subfolders, names with spaces and staged content that was different from the file on disk.
- The guides now say that the configurator asks for a name and email.
