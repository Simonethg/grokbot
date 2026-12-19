# Preset · Grants, funding and hackathons

For people, founders and small teams who want to find, qualify and apply to grants, funding calls, accelerators and hackathons.

> **How to think about your odds:** Go ahead and use this preset — it helps you find open calls, structure strong applications and build momentum. Just keep expectations realistic about your **probability of approval**: your odds are **much higher** if you (or your team) have already won **at least a 3rd-place prize in a hackathon**. If you have not placed in one yet, your probability of winning a grant right away is **significantly lower**, so use this team to enter hackathons first, build proof of execution and raise your odds for future grants.

> **Heads-up before starting:** This preset works well if you (or your team) have already won **at least a 3rd-place prize in a hackathon**. Without that track record, it will not yield much on its own — focus on shipping and placing in a hackathon first.

## What is a grant?

A grant is money or support given to a project, usually without giving shares of the company in return. Each grant has rules: who can apply, what the project must do, deadlines, required documents and how the money must be used and reported.

## What it does

- **Search:** finds open calls on official sites.
- **Qualification:** checks eligibility, fit, effort and deadline, and gives a go / no-go recommendation.
- **Live verification:** checks dates, amounts, requirements and rules only on official sources, and records the date of the check.
- **Deliverables:** drafts answers, proposals, budgets, pitch decks in open formats, demo videos and repository checklists.
- **Anti-error checklist:** final review before submission.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Coordinates the search and applications | Creates bots or connects apps |
| Grant scout | Finds open calls, verifies them on official sources and checks if you fit | Registers on platforms |
| Calendar and deadlines | Keeps the calendar of deadlines and reminders | Accepts invitations or commits to dates |
| Application writer | Drafts answers, proposals, budgets and deliverables for each call | Submits applications or signs |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Reading official pages and rules | agent-browser (https://github.com/vercel-labs/agent-browser), read-only | Playwright | Manual reading in the browser | On Linux run `playwright install-deps` (agent-browser uses Playwright browsers) |
| Tracking calls and calendar | Markdown + CSV | LibreOffice Calc | Calendar `.ics` files | `.ics` works on macOS, Windows, Linux and phones |
| Application documents | Markdown exported with Pandoc | LibreOffice Writer | — | Same on the three systems |
| Pitch deck | HTML/CSS slides exported to PDF with Playwright | LibreOffice Impress | reveal.js | On Linux run `playwright install-deps` |
| Demo video | FFmpeg + OBS Studio (recording) | Kdenlive | — | Hardware encoding is faster on Apple Silicon and GPUs |
| Repository checks before sharing | Git + gitleaks (secret scan) | Manual review of the diff | — | Same on the three systems; on Windows install gitleaks with Winget or Scoop |


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Sample result

Illustrative qualification table. Calls and data are placeholders.

| Call | Organizer | Deadline (verified on) | Eligibility | Fit | Effort | Recommendation |
|---|---|---|---|---|---|---|
| [FILL: call A] | [FILL] | [FILL: date] (checked [FILL: date] on official site) | Yes | High | Medium | Go |
| [FILL: call B] | [FILL] | [FILL: date] (not verified: page offline) | Unknown | Medium | High | Wait for verification |
| [FILL: hackathon C] | [FILL] | [FILL: date] (checked [FILL: date]) | No: country not eligible | — | — | No-go |

**Anti-error checklist before submission**

- [ ] Deadline, time zone and submission link verified on the official site, with the date of the check.
- [ ] Eligibility confirmed for the applicant and the country.
- [ ] Every required field, document and format included.
- [ ] Word or character limits respected.
- [ ] No invented metrics, users, partners or achievements.
- [ ] No wallet, bank account or tax ID written outside the official form.
- [ ] Public repository scanned for secrets.
- [ ] Logos and brands check done.
- [ ] Owner approved the submission.

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Describe your project in the `[FILL: ...]` fields.
