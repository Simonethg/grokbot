# Preset · Paid ads on Meta (Facebook and Instagram)

For people and small businesses who run or want to run paid ads on Facebook and Instagram: creative strategy, copy, campaign structure, pixel and audiences, testing and reports. Everything is prepared in draft.

> **Budget notice:** plan at least **USD 200 of investment for the testing stage alone**, before expecting good results. This is ad spend paid to Meta, not a tool cost. The bots never activate campaigns or raise budgets without your approval.

## What it does

- **Creative strategy for Andromeda:** Meta's ad retrieval system (Andromeda) matches many different creatives to people, so the preset prepares a **diverse creative matrix** instead of many small variations of the same ad.
- **Copy:** hooks, primary text, headlines and calls to action, with variants that differ in angle, format and audience.
- **Campaign structure:** objective, campaign, ad sets, ads, budget with cap, placements and schedule, in draft.
- **Pixel and audiences:** tracking plan (Meta Pixel and Conversions API events), custom audiences and exclusions, respecting privacy rules.
- **Testing and reading results:** what to test, how long to wait, when to pause and when to scale, based only on verified data.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Coordinates the campaign and brings you drafts | Creates bots or connects apps |
| Creative strategy | Creative matrix, concepts, briefs for images and videos | Publishes creatives |
| Copywriting | Copy variants, hooks and calls to action | Publishes copy |
| Campaign setup | Campaign structure, pixel and audiences plan, checklist | Activates campaigns, changes budgets or pixel settings |
| Reporting | Reads results in read-only mode and writes reports | Shares reports |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Creative matrix, plans and reports | Markdown + CSV (LibreOffice Calc to view) | SQLite (many campaigns) | — | Same on the three systems |
| Static creatives and sizes (1:1, 4:5, 9:16) | HTML/CSS template rendered with Playwright | ImageMagick + Python (Pillow) | Inkscape | On Linux run `playwright install-deps`; on Windows install ImageMagick and Python with Winget or Scoop |
| Video creatives and cuts | FFmpeg | Kdenlive | Shotcut | Hardware encoding is faster on Apple Silicon and on GPUs |
| Subtitles for video ads | faster-whisper | Whisper (open source) | whisper.cpp | whisper.cpp is well optimized for Apple Silicon; faster with NVIDIA CUDA |
| Landing page and pixel check (read-only) | Playwright + browser developer tools | Firefox developer tools (manual) | — | On Linux run `playwright install-deps` |
| Reading the ads account | Ads Manager in the browser, read-only, by you or with your session | CSV export from Ads Manager | — | Same on the three systems; no paid third-party dashboards |


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Sample result

Illustrative creative matrix for a public brand (SimonethG), in draft. No results are shown because none were measured.

| # | Angle | Format | Hook | Call to action | Status in the CRM |
|---|---|---|---|---|---|
| 1 | Problem | Vertical video 9:16, talking head | "¿Probás tu web solo cuando algo se rompe?" | Learn more | Draft |
| 2 | Result | Carousel 1:1, 4 cards | "De cero a tu primer plan de pruebas" | Sign up | Draft |
| 3 | Behind the scenes | Image 4:5, real screenshot | "Así se ve una checklist de QA bien hecha" | Learn more | Draft |
| 4 | Objection | Vertical video 9:16, subtitles | "No necesitás saber programar para empezar" | Sign up | Draft |
| 5 | Social proof | Image 1:1, only verified testimonials | "[FILL: verified testimonial]" | Learn more | Draft |

**Campaign structure (draft)**

```
Campaign: [FILL: objective, for example Sales]
└── Ad set 1: broad audience, pixel event = Purchase, budget cap = [FILL]
    ├── Ad 1 · Angle: Problem
    ├── Ad 2 · Angle: Result
    ├── Ad 3 · Angle: Behind the scenes
    ├── Ad 4 · Angle: Objection
    └── Ad 5 · Angle: Social proof
```

Testing budget: at least USD 200 for the testing stage alone.

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Fill in your offer, audience, budget cap and pixel status.

## What you need

- Access to your Meta Ads Manager and Business settings (you log in yourself).
- Your brand kit with official logos.
- Your landing page or store link.
