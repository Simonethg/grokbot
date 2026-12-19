# Preset · Web accessibility (ADA / WCAG 2.2 AA)

For people, designers and developers who want accessible websites and apps: audits and design reviews against WCAG 2.2 level AA and the accessibility expectations linked to the ADA (Americans with Disabilities Act) and similar laws in other countries.

## What it does

- **Audit:** automated checks plus manual checks: semantic HTML, headings and landmarks, keyboard navigation and visible focus, contrast in light and dark mode, forms and errors, ARIA, images and alt text, media and captions, zoom and reflow, target size, motion.
- **Design review:** before building, checks colors, typography, focus states, forms and components.
- **Fixes in draft:** proposes code or design changes with the WCAG criterion for each one.
- **Report:** findings by criterion and severity, with evidence and suggested fixes.
- **Accessible content:** alt text, link text, headings and captions.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Plans the audit and brings you the report | Creates bots or connects apps |
| Automated checks | Runs axe-core, Lighthouse and Playwright checks | Changes the site |
| Manual checks | Keyboard, screen reader, zoom, contrast in both modes | Changes the site |
| Fixes and content | Proposes fixes in draft and writes alt text and labels | Pushes code or publishes |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Automated accessibility checks | axe-core with Playwright (`@axe-core/playwright`) | Lighthouse | Pa11y | On Linux run `playwright install-deps` |
| Browser walkthrough and screenshots | agent-browser (https://github.com/vercel-labs/agent-browser) | Playwright | Firefox accessibility inspector (manual) | On Linux run `playwright install-deps` |
| Contrast (light and dark mode) | Colour contrast tools in Firefox or Chrome developer tools | axe-core contrast results | — | Same on the three systems |
| Screen reader (manual) | VoiceOver (included in macOS) | NVDA (free, Windows) | Orca (Linux, GNOME) | Each system has its own screen reader; test with the one of your system and say which one you used |
| Keyboard navigation | Manual test with Tab, Shift + Tab, Enter, Space and Esc | Playwright keyboard scripts | — | Same on the three systems |
| Reports | Markdown | LibreOffice Writer (PDF) | — | Same on the three systems |

Automated tools find only part of the problems. Manual checks with keyboard and screen reader are always needed.


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## WCAG 2.2 AA checklist (short version)

- [ ] **Semantic HTML:** landmarks (`header`, `nav`, `main`, `footer`), one `<h1>`, headings in order.
- [ ] **Keyboard:** everything works with the keyboard; focus is visible; no keyboard traps; skip link to main content.
- [ ] **Focus not obscured (2.4.11):** sticky headers or banners do not hide the focused element.
- [ ] **Contrast:** text at least 4.5:1 (3:1 for large text); interface components and focus indicators at least 3:1, in light and dark mode.
- [ ] **Images:** meaningful alt text; decorative images with empty alt.
- [ ] **Forms:** visible labels, instructions, errors described in text and linked to the field.
- [ ] **ARIA:** only when native HTML is not enough; correct roles, names and states.
- [ ] **Zoom and reflow:** usable at 200% zoom and at 320 px width without horizontal scroll.
- [ ] **Target size (2.5.8):** at least 24 × 24 CSS px, or enough spacing.
- [ ] **Dragging (2.5.7):** drag actions have a single-pointer alternative.
- [ ] **Media:** captions for video, transcripts for audio.
- [ ] **Motion:** animations respect reduced motion preferences; nothing flashes more than 3 times per second.
- [ ] **Language:** `lang` attribute on the page.

## Sample result

Illustrative audit extract for a demo page, in light and dark mode.

| # | WCAG criterion | Finding | Severity | Evidence | Suggested fix |
|---|---|---|---|---|---|
| 1 | 1.4.3 Contrast (Minimum) | Gray text on white: 2.8:1 | Serious | Contrast measurement, light mode | Darken the text to reach 4.5:1 |
| 2 | 1.4.11 Non-text Contrast | Focus ring not visible in dark mode | Serious | Keyboard screenshot, dark mode | Use a focus color with 3:1 contrast in both modes |
| 3 | 2.1.1 Keyboard | The menu opens only on mouse hover | Critical | Tab navigation | Open it with Enter or Space and close it with Esc |
| 4 | 1.1.1 Non-text Content | Logo image without alt text | Moderate | Page source | `alt="[brand name]"` |
| 5 | 2.4.11 Focus Not Obscured | Sticky footer covers the focused button on mobile | Moderate | Mobile screenshot | Add scroll padding |

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Tell the bot which site or design to review.

This preset helps you improve accessibility. It is not legal advice.
