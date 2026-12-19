# Contributing

Thanks for helping! This repository collects safe, reusable configurations for Grok Bot. Contributions are welcome in three areas:

- **Presets** for a type of business or activity (`presets/<name>/`).
- **Skills** that any preset can reuse (`core/skills/`).
- **Translations and guides** for people (`docs/es/`, `docs/pt-BR/`, `docs/en/`).

## How to propose a change

1. Open an issue first if the change is big (a new preset, a new skill, a change to `core/AGENTS.md`). Describe who it is for and what problem it solves.
2. Fork the repository and create a branch.
3. Make your change following the conventions below.
4. Run `make hooks` once, so the checks run before each commit, and `make check` before you open the pull request. You only need Python 3.9 or later. Without `make`, run the commands listed in the `Makefile`.
5. Complete the sanitization checklist below and paste it into your pull request.
6. Open the pull request with a short description: what changed, who it helps, and how you tested it.

## Conventions

- **Folders, not branches,** organize content: one folder per preset on `main`.
- Preset folder names: lowercase, words separated by hyphens (`marketing-video`).
- Each preset has:
  - `README.md`: for people. What the preset is for, which bots it creates, and how to use it.
  - `bot-setup.md`: for the bot. The setup text for each bot in the team.
  - `workflows.md`: for the bot. Step-by-step processes, routines and example requests.
- Files the bot reads (`core/`, `presets/*/bot-setup.md`, `presets/*/workflows.md`) are written in **English**, and must keep the rule: *reply in the user's language*.
- Guides for people live in `docs/` and can be translated.
- Use placeholders for anything personal: `[FILL: your business name]`, `[FILL: your spending cap]`, `[FILL: your tools]`.
- Keep the safety rules: nothing is sent, published, bought or deleted without the user's approval; secrets never go into the chat; spending caps apply.
- Write short, clear sentences. Assume the reader is not technical.
- Keep the same structure in the four READMEs and the three guides. `make check` compares them.
- Do not change the section names, the global rules or the required files of a preset without agreeing on it in an issue first.
- Do not add executable code, installers or external scripts to presets. Configuration is plain Markdown.

## Sanitization checklist (required before every pull request)

Copy this list into your pull request and tick every item:

- [ ] No real email addresses (use `[FILL: your email]` if needed).
- [ ] No phone numbers.
- [ ] No wallet addresses, bank accounts, tax IDs or identity document numbers.
- [ ] No passwords, API keys, tokens, cookies or recovery codes, not even expired ones.
- [ ] No names of private projects, clients, students, employees or companies you work with under confidentiality.
- [ ] No local paths from your computer (home folders, work folders, user names).
- [ ] No screenshots or files with personal data, account menus or private repositories.
- [ ] No links to private documents, private drives or shared links with access tokens.
- [ ] No real customer conversations, orders or payment records; use invented, clearly generic examples.
- [ ] Placeholders use the format `[FILL: ...]`.
- [ ] `make check` passes.
- [ ] I read the whole diff once more, line by line, looking for anything personal.

If you are not sure whether something is private, leave it out.

## Reporting a leak

If you find private data in this repository, do **not** open a public issue with it. Follow [SECURITY.md](SECURITY.md).

## Code of conduct

Be respectful. Reviews focus on clarity, safety and usefulness.
