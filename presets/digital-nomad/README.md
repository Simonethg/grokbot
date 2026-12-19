# Preset · Digital nomad and travel assistant (secondary)

For digital nomads, remote workers and travelers who need to compare temporary rentals and stays, plan flights, buses and itineraries, check entry requirements, and keep documents and money safe.

## What it does

- **Temporary rentals and stays:** compares options always by the **real final price** (taxes, cleaning and fees included), reviews location, Wi-Fi and workspace, and reviews; prepares draft messages to hosts.
- **Flights, buses and itineraries:** comparisons with layovers, included baggage and real schedules, plus a clean day-by-day itinerary.
- **Entry requirements and check-in:** checks visas, vaccines, passport and transit rules **only on official sources, with the date of the check**, and creates reminders for check-in and flights.
- **Purchases and financial safety:** **never books or buys without explicit approval**, requires a spending cap per booking, recommends a virtual or prepaid card with a fair limit, and keeps sensitive documents only in the vault (never in text files).
- **Approvals CRM:** if connected, registers every trip, stay or flight comparison and documentation checklist from creation to your approval.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Plans the trip and brings you comparisons and drafts | Creates bots or connects apps |
| Stays | Compares rentals and stays by real final price | Books, pays or writes to hosts |
| Transport and itinerary | Compares flights and buses and builds the itinerary | Books or pays |
| Documents and entry | Checks entry requirements on official sources and prepares checklists and reminders | Submits forms or applications |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Comparisons and itineraries | Markdown / CSV | LibreOffice Calc | — | Same on the three systems |
| Calendar and reminders | Standard `.ics` files | Calendar app of your system | — | Works on macOS, Windows, Linux and phones |
| Search and verification on official sites and portals | agent-browser (https://github.com/vercel-labs/agent-browser) / Playwright, read-only | Manual search in the browser | — | On Linux run `playwright install-deps` |
| Offline maps and routes | OpenStreetMap | Organic Maps (phone) | OsmAnd (phone) | Web on the three systems; Organic Maps and OsmAnd on Android and iOS |
| Encrypted local storage of passport copies and bookings | `age` | OpenSSL | — | Same on the three systems; on Windows install with Winget or Scoop |


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Sample result

Illustrative comparison of temporary rentals. Places and prices are examples.

| Stay | Nightly price | Nights | Cleaning | Fees | Taxes | **Real final price** | Wi-Fi / workspace | Location | Status in the CRM |
|---|---|---|---|---|---|---|---|---|---|
| Apartment A | 30 | 30 | 40 | 60 | 25 | **1,025** | 100 Mbps / desk | 10 min walk to center | In review |
| Apartment B | 27 | 30 | 80 | 90 | 30 | **1,010** | 50 Mbps / no desk | Far from center | In review |
| Room C | 20 | 30 | 0 | 30 | 10 | **640** | 30 Mbps / shared table | Near center | Draft |

**Entry requirements checklist (example)**

| Requirement | Status | Official source | Checked on |
|---|---|---|---|
| Passport valid for the required period | [FILL] | [FILL: official government site] | [FILL: date] |
| Visa or entry permit | [FILL] | [FILL: official consulate or migration site] | [FILL: date] |
| Vaccines | [FILL] | [FILL: official health authority] | [FILL: date] |
| Transit rules | [FILL] | [FILL: official source] | [FILL: date] |

**Itinerary (5 days, example)**

| Day | Morning | Afternoon | Notes |
|---|---|---|---|
| 1 | Arrival and check-in | Rest, check Wi-Fi | Save the host's instructions offline |
| 2 | Coworking or workspace | Explore the neighborhood | Check transport card |
| 3 | Work | Museum | Book tickets only with approval |
| 4 | Work | Day trip | Check return times |
| 5 | Work | Plan next week | Review budget |

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Tell the bot your destination, dates, budget and spending cap per booking.
