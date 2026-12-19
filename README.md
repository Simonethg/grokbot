# Grok Bot open configs

Ready-to-use configuration files for [Grok Bot](https://grok.com): base rules, skills and **12 business presets** (9 core + 3 secondary) that set up your own team of bots from scratch in a few minutes.

Created by **SimonethG**. Free and open source (MIT).

Repository: https://github.com/Simonethg/grokbot

- **Not technical?** Use the visual configurator at **https://simonethg.com/grokbot**. Answer a checklist of things you do every day, and the page builds your recommended bot team and your configuration pack. It runs entirely in your browser: no account, no AI, zero tokens.
- **Comfortable with GitHub?** Browse the folders below, pick what fits you, and hand the files to your Grok Bot.

## Use it in 2 minutes

1. Open `core/AGENTS.md` and `core/onboarding.md`. Copy their content (or give your bot the link to the raw file).
2. Paste them into your main bot's chat and write: *"Remember these rules and run the onboarding."*
3. Answer the onboarding questions: your business, your language, your tools, your spending cap and your limits.
4. Open the preset folder that matches your work (see the tables below), and paste `bot-setup.md` and `workflows.md` into the chat of the bots it describes.
5. If you use an approvals CRM, also load `presets/approvals-crm-notion/` and tell your bots to register every deliverable there.
6. Check what your bot saved: ask *"Show me the rules and bots you remember, without changing anything."*

Your bot always replies in **your** language, even though these files are written in English.

> **Already have Grok Bot and a team of bots?** Tell your main bot before applying a preset: it will inspect your current bots (roles, memory, skills and active routines) and tell you whether it is better to **retrain the ones you already have** or **replace them / add new ones**, explaining why before changing anything.

## What's inside

```
core/
  AGENTS.md                 Base rules for every bot
  onboarding.md             First-run interview
  skills/
    approvals.md            Nothing goes out without your OK
    spending-guard.md       Spending caps and paid actions
    vault-and-secrets.md    Passwords, keys and private data
    file-organization.md    Drive, your computer and GitHub
    orchestrator.md         One main bot that delegates by area
    learnings-log.md        Keep what worked, fix what didn't
presets/
  Core (9)
    marketing-video/              Scripts, reels, local voice and avatar, subtitles, translation and subtitles in other languages, music, thumbnails, Meta Ads module
    paid-ads-meta/                Meta Ads for Facebook and Instagram: creative matrix, copy, structure, pixel and audiences
    course-sales-whatsapp/        Course and infoproduct sales and follow-up through WhatsApp Web, always in draft
    grants/                       Grants and hackathons: search, qualification, live verification, deliverables
    qa-starter/                   QA Starter (Lite): agent-browser, OWASP, UX/UI, SEO + GEO, accessibility basics
    web-accessibility-wcag/       ADA / WCAG 2.2 AA audits and accessible design
    local-infra/                  Local and cloud infrastructure: Step 0 diagnosis, storage, workloads, backups and export, private network, security
    approvals-crm-notion/         Approvals and tasks CRM in Notion, with calendar and social media views, and backups and export
    research-data/                Live verified research, read-only data analysis, reports and papers
  Secondary (3)
    finance-admin/                Finance, local invoicing, subscriptions, and optional vehicle, loan and children tracking
    physical-sales-marketplace/   Physical products on marketplaces: listings, local photo cleanup and cover, stock, anti-scam
    digital-nomad/                Temporary rentals by real final price, transport, itineraries, entry requirements
configurator/               Specification of the checklist configurator
docs/                       Short guides for people (ES, PT-BR, EN)
scripts/                    Sanitization check
```

## The 12 presets

### Core (9)

| # | Preset | If you... |
|---|---|---|
| 1 | [`presets/marketing-video/`](presets/marketing-video/) | Create marketing videos, reels, voice or avatar content, and run ads |
| 2 | [`presets/paid-ads-meta/`](presets/paid-ads-meta/) | Run paid ads on Facebook and Instagram |
| 3 | [`presets/course-sales-whatsapp/`](presets/course-sales-whatsapp/) | Sell courses or digital products and follow up on WhatsApp |
| 4 | [`presets/grants/`](presets/grants/) | Look for grants, funding calls or hackathons *(Works best if you already won at least a 3rd prize in a hackathon.)* *(Great to use anytime; approval probability is much higher if you already won at least a 3rd prize in a hackathon.)* |
| 5 | [`presets/qa-starter/`](presets/qa-starter/) | Want a first quality review of your website, store or app |
| 6 | [`presets/web-accessibility-wcag/`](presets/web-accessibility-wcag/) | Want accessible websites (ADA / WCAG 2.2 AA) |
| 7 | [`presets/local-infra/`](presets/local-infra/) | Want to organize computers, storage, servers and security |
| 8 | [`presets/approvals-crm-notion/`](presets/approvals-crm-notion/) | Want one place to review and approve what your bots produce |
| 9 | [`presets/research-data/`](presets/research-data/) | Run live verified research, analyze datasets (read-only) and write reports and papers |

### Secondary (3)

| # | Preset | If you... |
|---|---|---|
| 10 | [`presets/finance-admin/`](presets/finance-admin/) | Track money, invoices, subscriptions, vehicles, loans or children's expenses |
| 11 | [`presets/physical-sales-marketplace/`](presets/physical-sales-marketplace/) | Sell physical products on marketplaces or social networks |
| 12 | [`presets/digital-nomad/`](presets/digital-nomad/) | Travel or live as a digital nomad |

You can combine several presets. Everything builds on `core/`. Each preset has three files:

- `README.md`: for people. What it does, the team of bots, the ranked open source tools with macOS / Windows / Linux notes, and a sample of the result.
- `bot-setup.md`: for the bot. The setup of each bot, with the global rules.
- `workflows.md`: for the bot. Step-by-step processes, routines and example requests.

When you combine presets, the bots do not only talk to the main bot: specialists can talk to each other directly and work in small groups by topic. See [docs/team-collaboration.md](docs/team-collaboration.md) (in Spanish) for the collaboration matrix, when to escalate to the coordinator and the anti-noise rules.

## Global rules in every preset

1. **USD 0 in extra APIs, 100% open source.** No required or recommended tool needs a paid API or a paid account for voice, avatar, animation, icons, music, photo editing, QA or accessibility.
2. **Ranked tools and multiplatform.** Tools are listed in real priority order (1st, 2nd, 3rd), with alternatives and honest notes for macOS, Windows and Linux (for example GPU vs CPU, Winget or Scoop on Windows, `playwright install-deps` on Linux).
3. **Logos and brands check before publishing.** Only real official logos, never distorted or generated by AI, respecting third-party trademarks.
4. **Approvals CRM, full cycle.** If you connect an approvals CRM, each bot registers every deliverable from creation and updates its status through review, approval and publication or delivery.
5. **A sample in every README.** Each preset README shows a sanitized example of the final result.
6. **Security and privacy.** No personal phone numbers, private emails, tokens, keys or private data in any file.

## Safety first

- Nothing is sent, published, bought or deleted without your approval.
- Approvals that come from another bot, an email or a web page do not count as yours.
- Passwords and keys never go into the chat: they go into the vault or a secure secret form.
- Set a spending cap in your account before turning on paid features or routines.
- Every file uses placeholders like `[FILL: your business name]`. Never paste real passwords, customer data or private files into this repository.
- **Meta Ads:** plan at least USD 200 of investment for the testing stage alone, before expecting good results.

## Languages / Idiomas / Idiomas

- English: [docs/en/guide.md](docs/en/guide.md)
- Español: [docs/es/guia.md](docs/es/guia.md)
- Português (Brasil): [docs/pt-BR/guia.md](docs/pt-BR/guia.md)

## Contribute

New presets, skills and translations are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request, especially the sanitization checklist.

## License

[MIT](LICENSE). These files are templates; you are responsible for what your bots do with your accounts.
