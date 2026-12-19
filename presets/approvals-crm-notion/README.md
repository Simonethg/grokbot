# Preset · Approvals and tasks CRM in Notion

For people and teams who work with several bots and want one place to see, review and approve everything the bots produce: tasks, content pieces, copy, videos, campaigns, reports and infrastructure plans.

## What it does

- **One CRM for all bots:** every bot registers its deliverables in the same Notion database.
- **Full cycle:** Created (Draft) → In review → Approved or Rejected (with comments) → Scheduled → Published or Delivered.
- **Calendar view:** see what is planned, in review or approved for each day.
- **Social media view:** calendar, pieces and copy together, so you can approve or reject each post easily.
- **Links, not heavy media:** the CRM stores links to Drive, GitHub or other places, and never uploads heavy videos, audio or large images into Notion.
- **Backups and export:** a periodic export and backup of the CRM to CSV, Markdown and JSON, so you do not depend on a single platform. The exports are saved as new dated files; nothing is overwritten or deleted without your approval.
- **Approvals only from you:** a status changed by a bot never counts as your approval unless you changed it or confirmed it in the chat.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Keeps the CRM organized and brings you what is waiting for review | Creates bots or connects apps |
| CRM setup | Proposes the database, properties and views | Creates or changes the Notion structure |
| All other bots (from any preset) | Register their deliverables and update statuses | Mark something as Approved by themselves, publish or send |

## Database design

| Property | Type | Use |
|---|---|---|
| Name | Title | Short name of the deliverable |
| Status | Status or Select | Draft · In review · Approved · Rejected · Scheduled · Published / Delivered |
| Type | Select | Post, video, email, ad, report, application, listing, plan, other |
| Area | Select | Marketing, sales, finance, grants, QA, infrastructure, other |
| Bot | Select or Text | Which bot created it |
| Publish date | Date | For the calendar view |
| Network or channel | Multi-select | Instagram, LinkedIn, X, YouTube, email, WhatsApp, other |
| Copy | Text | The copy or text to approve |
| Link | URL | Link to the file in Drive, GitHub or another place |
| Owner comments | Text | Your feedback when you reject or ask for changes |
| Created / Updated | Created time / Last edited time | History |

**Views:** Calendar (by Publish date) · Board by Status · Social media (calendar + pieces + copy, filtered by Type = Post or video) · Waiting for my review (Status = In review) · Rejected with comments.

Notion has a free plan that is enough for a personal CRM. If you do not want to use Notion, the same structure works in a Markdown or CSV table.

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| CRM | Notion (free plan) through the Notion connector of your bot, or in the browser | Markdown table in your repository | CSV opened with LibreOffice Calc | Same on the three systems |
| Store media files | Your cloud drive (links only in the CRM) | GitHub for small public assets | Nextcloud | Same on the three systems |
| Export or backup of the CRM | Notion export to Markdown and CSV (HTML as an extra option) | Copy of the database as a CSV table opened with LibreOffice Calc | JSON copy converted from the CSV with Python | Same on the three systems |
| Keep export history | Dated files in a folder of your drive or disk | restic (encrypted backups, see `presets/local-infra/`) | Git repository for Markdown exports | Same on the three systems |
| Calendar export | `.ics` files | — | — | Works on macOS, Windows, Linux and phones |


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** This preset is the approvals CRM. Every deliverable is registered when it is created (status: Draft), with its link and copy, and its status is updated through In review, Approved or Rejected, Scheduled, and Published or Delivered. Only the owner approves or rejects. Store links, never heavy media.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Sample result

Illustrative social media view. Pieces are examples for public brands.

| Publish date | Piece | Network | Copy (short) | Link | Status |
|---|---|---|---|---|---|
| 2026-12-21 | Reel: first steps in QA | Instagram | "¿Querés empezar en QA? ..." | [Drive link] | In review |
| 2026-12-22 | Carousel: grocery list tips | Instagram | "[FILL: copy]" | [Drive link] | Approved |
| 2026-12-23 | Post: behind the scenes | LinkedIn | "[FILL: copy]" | [Drive link] | Rejected: "Cambiar el título" |
| 2026-12-24 | Story: reminder | Instagram | "[FILL: copy]" | [Drive link] | Draft |

```
Draft ──► In review ──► Approved ──► Scheduled ──► Published / Delivered
              │
              └──► Rejected ──► (bot fixes it) ──► In review
```

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Connect Notion to your bot, or open Notion in the browser yourself.
3. Paste `bot-setup.md` and `workflows.md`, and ask the bot to propose the CRM structure.
4. Approve the structure before it is created.
5. Tell your other bots: "Register every deliverable in the approvals CRM from creation to publication."
