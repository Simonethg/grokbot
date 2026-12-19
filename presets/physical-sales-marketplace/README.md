# Preset · Physical product sales on marketplaces and social networks (secondary)

For people who sell physical products on marketplaces and social networks: listings, product photos, prices, stock, customer questions, orders and shipping.

## What it does

- **Listings and catalog:** clear titles, descriptions, frequent questions, price comparison with the market and photo checklist, without promising features the product does not have.
- **Local photo cleanup and cover (100% open source):**
  - Receives photos taken "any way" with the phone.
  - Cleans messy backgrounds, light, framing and overall neatness locally: **1st rembg + ImageMagick / Python (Pillow) → 2nd GIMP / Upscayl**.
  - Always works on copies, never touches the originals, and **never hides real defects** of the product.
  - Automatically creates the **cover photo** with the important data (short title, key price, condition or size, real logo of the business if it applies) using **Playwright + HTML/CSS/SVG**.
- **Customer support and anti-scam:** drafts replies to questions, detects typical scam signals (fake receipts, requests to pay outside the platform, suspicious hurry) and never confirms a payment without checking it.
- **Orders, stock and shipping:** basic stock control, restock alerts, order status and follow-up messages (always drafts until your OK).

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Coordinates listings, sales and orders | Creates bots or connects apps |
| Listings | Product titles, descriptions, price comparison | Publishes, edits or removes listings |
| Product photos | Cleans photos on copies and creates the cover | Publishes photos or changes originals |
| Customer support | Answers to questions, negotiation drafts, anti-scam warnings, after-sales messages | Sends messages or agrees on prices |
| Orders and stock | Order tracking, stock alerts and shipping checklist | Confirms shipments, refunds or cancels orders |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Background removal | rembg | GIMP (manual selection) | — | rembg downloads its model the first time; faster with GPU, slower on CPU |
| Light, crop, resize, compression, WebP | ImageMagick + Python (Pillow) | GIMP | — | Same on the three systems; on Windows install ImageMagick and Python with Winget or Scoop |
| Upscaling low-resolution photos | Upscayl | ImageMagick (Lanczos resize) | GIMP | Upscayl uses the GPU (Vulkan); on computers without a compatible GPU it is slow or unavailable |
| Cover photo with key data | Playwright + HTML/CSS/SVG template | Inkscape (SVG template) | ImageMagick (text overlay) | On Linux run `playwright install-deps` |
| Catalog, stock and orders | CSV / Markdown + local Python scripts | LibreOffice Calc | SQLite (hundreds of SKUs) | Same on the three systems |
| Price research on marketplaces | agent-browser (https://github.com/vercel-labs/agent-browser) or Playwright, read-only, respecting site limits | Manual search | — | On Linux run `playwright install-deps` |


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Sample result

Illustrative listing for a demo store. Product and prices are examples.

**Photo flow**

```
Phone photos (any way) ──► copy to drafts/ ──► rembg (background) ──► ImageMagick / Pillow (light, crop, size)
                                                     │
                                                     └──► GIMP / Upscayl if needed ──► clean photos (originals untouched)
                                                                                         │
                                                                                         └──► Playwright + HTML/CSS/SVG ──► cover photo
```

**Cover photo layout (HTML/CSS/SVG rendered to PNG)**

```
┌──────────────────────────────┐
│ [real logo]                  │
│                              │
│        [clean product]       │
│                              │
│ Short title                  │
│ Price · Condition · Size     │
└──────────────────────────────┘
```

**Listing**

| Field | Content |
|---|---|
| Title | Stainless steel water bottle 750 ml, insulated |
| Condition | New |
| Price | [FILL: price] |
| Description | Keeps drinks cold or hot. Includes lid. Real photos; small mark on the base shown in photo 4. |
| Photos | 1 cover · 2 front · 3 side · 4 detail of the mark |

**Stock and prices**

| SKU | Product | Stock | Price | Restock alert |
|---|---|---|---|---|
| BOT-750 | Bottle 750 ml | 12 | [FILL] | Below 5 |
| BOT-500 | Bottle 500 ml | 3 | [FILL] | Yes |

**Anti-scam checklist**

- [ ] Payment confirmed only in the platform or in your account, never from a screenshot alone.
- [ ] Buyer asks to continue outside the platform or by a link: warn the owner.
- [ ] Suspicious hurry, overpayment or request for a refund of the difference: warn the owner.
- [ ] Never share codes, passwords or verification links.

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Fill in your products, marketplaces and shipping options in the `[FILL: ...]` fields.
