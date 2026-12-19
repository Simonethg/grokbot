# Preset · Course sales with WhatsApp

For people who sell courses, workshops or digital products: from ads and landing pages to conversations and closing on WhatsApp, plus follow-up.

> **WhatsApp access:** for now, this preset uses **only WhatsApp Web**, opened in the browser with your own session. It does not recommend unofficial libraries or bridges. Always prepare drafts first; nothing is sent without your OK.

## What it does

- **Funnel:** ad drafts, landing page review, lead magnets and a simple tracking plan.
- **Sales conversations:** reply drafts, answers to frequent questions, objection handling and closing scripts.
- **Follow-up:** list of pending conversations, follow-up drafts within your limit, and welcome drafts after purchase.
- **Reports:** weekly funnel report with verified numbers only.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Coordinates the funnel and brings you drafts and summaries | Creates bots or connects apps |
| Funnel and ads | Ad drafts, landing page review, lead magnets and tracking plan | Publishes ads or changes budgets |
| WhatsApp sales | Reply drafts, answers to frequent questions, closing scripts | Sends messages to anyone |
| Follow-up | Follow-up drafts, reminders and list of pending conversations | Sends reminders |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| WhatsApp conversations | WhatsApp Web in your browser (read and draft; you send) | WhatsApp desktop app (manual, by you) | — | Same on the three systems. You scan the QR code yourself; the bot never asks for your codes |
| Funnel sheets and pending lists | CSV + Markdown | LibreOffice Calc | SQLite | Same on the three systems |
| Landing page review (mobile, speed, accessibility) | Playwright screenshots | Firefox developer tools (manual) | Lighthouse (open source) | On Linux run `playwright install-deps` |
| Voice notes transcription (if a lead sends audio) | faster-whisper | Whisper (open source) | whisper.cpp | whisper.cpp is well optimized for Apple Silicon; faster with NVIDIA CUDA |
| Lead magnet PDF or images | LibreOffice Writer (export to PDF) | HTML/CSS rendered with Playwright | Inkscape | Same on the three systems |


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Sample result

Illustrative drafts for a public course brand (AcademiaQA). Names and data are placeholders.

**Pending conversations**

| Lead | Question | Draft ready | Status in the CRM |
|---|---|---|---|
| Lead A | "¿El curso es para principiantes?" | Yes | In review |
| Lead B | "¿Tiene certificado?" | Yes | In review |
| Lead C | Asked for the price and did not answer | Follow-up 1 | Draft |

**Draft reply for Lead A**

> ¡Hola! Sí, el curso está pensado para empezar desde cero, paso a paso. ¿Querés que te pase el temario y las formas de pago?

**Draft reply for Lead B**

> ¡Hola! Sí, el curso incluye certificado. Te paso el link con toda la información: [FILL: course link]

The drafts are sent by you, or by the bot only after your explicit OK.

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Fill in your offer, prices and frequent questions in the `[FILL: ...]` fields.

## Privacy

Customer conversations contain personal data. The bots work with what you share with them, never collect contact lists on their own, and never copy conversations to public places.
