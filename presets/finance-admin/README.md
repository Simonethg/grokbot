# Preset · Finance and administration (secondary)

For people and small businesses who want to keep track of money: income and expenses, invoices and receipts, local invoicing, payments to collect, subscriptions, periodic reports, and optional tracking for vehicles, loans and children.

## What it does

- **Income, expenses and budget:** records by category, compares with the budget, flags unusual or duplicate charges.
- **Invoices and receipts:** organizes documents and prepares invoice drafts.
- **Local invoicing:** prepares invoices in your country's official invoicing system, for example **ARCA** in Argentina (formerly AFIP). Some countries offer an official API or web service for electronic invoicing; the bot checks which one applies to your country on the official tax authority site. **Every invoice is issued only after your explicit OK.**
- **Subscription monitoring:** keeps an active list of subscriptions, detects unused, forgotten or overlapping ones, and suggests cancellations or a better order, always as a suggestion.
- **Optional profile blocks** (the bot asks when it starts):
  - **Car or motorcycle:** tracking of **fines** on official local portals, with alerts before the voluntary payment discount expires, and vehicle due dates (insurance, inspection, taxes, registration).
  - **Loans or credit:** tracking of **installments**: paid, remaining, next due date and amount.
  - **Children:** tracking of **monthly fees and expenses**: school, activities, fixed and variable expenses per month.
- **Reports:** weekly or monthly reports and cash-flow summaries.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Coordinates finance tasks and brings you summaries | Creates bots or connects apps |
| Expenses and budget | Records expenses, compares them with the budget, flags unusual charges | Changes budgets or pays |
| Invoices and local invoicing | Organizes invoices and receipts, prepares invoice drafts in the local invoicing system | Issues, sends or cancels invoices |
| Subscriptions | Monitors subscriptions and suggests cancellations or reordering | Cancels or changes subscriptions |
| Profile tracking (optional) | Vehicle fines and due dates, loan installments, children's fees and expenses | Pays fines or installments |
| Reports | Weekly or monthly reports and cash-flow summaries | Shares reports with anyone |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Records and budgets | CSV + Markdown | LibreOffice Calc | SQLite (many records) | Same on the three systems |
| Reading receipts and invoices (PDF, photos) | Text extraction from PDF with Poppler (`pdftotext`) | Tesseract OCR for photos | Manual reading | On Windows install Poppler and Tesseract with Winget or Scoop |
| Local invoicing | Official website of your tax authority, in the browser, by you or with your session | Official API or web service, if your country offers one and you authorize it | — | Same on the three systems; certificates and keys stay in the vault |
| Portals for fines and vehicle due dates | Official local government portals, read-only | Official notifications by email, if you share them | — | Same on the three systems |
| Reminders | Calendar `.ics` files | Bot routines | — | `.ics` works on macOS, Windows, Linux and phones |
| Encrypted storage of financial documents | Local folder + `age` encryption | OpenSSL | — | Same on the three systems |


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Sample result

Illustrative monthly summary. Amounts and names are examples.

**Subscriptions**

| Subscription | Monthly cost | Last used | Overlaps with | Suggestion |
|---|---|---|---|---|
| Streaming A | [amount] | 2 months ago | Streaming B | Consider cancelling |
| Cloud storage | [amount] | This week | — | Keep |
| Design tool | [amount] | Never | — | Consider cancelling |

**Optional blocks**

| Block | Item | Status | Next date | Amount |
|---|---|---|---|---|
| Car or motorcycle | Fine [reference] on official portal | Pending | Voluntary payment discount until [date] | [amount] |
| Car or motorcycle | Vehicle inspection | Due soon | [date] | [amount] |
| Loan | Installment 7 of 24 | 6 paid, 18 remaining | [date] | [amount] |
| Children | School monthly fee | Paid | [date] | [amount] |
| Children | Swimming lessons | Pending | [date] | [amount] |

**Invoice draft (local invoicing)**

```
System: ARCA (Argentina) or your country's official system
Customer: [FILL]
Concept: [FILL]
Amount: [FILL]
Status: Draft, waiting for your OK before issuing
```

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Answer the profile questions: country, and whether you have a car or motorcycle, loans, or children.

## Important

These bots organize information and prepare drafts. They do not replace an accountant or tax advisor, and they never move money on their own.
