# Preset · QA Starter (Lite)

A starter kit for people who want to check the quality of their own website, landing page, online store or small app, even without a QA background. It covers a first review of functionality, security basics, UX/UI, SEO and GEO, and accessibility basics, with clear findings and evidence.

This is a **lite** version: it helps you find and describe the most common problems. For deeper training in QA with AI, see [AcademiaQA](https://academiaqa.com) and its TestingAI courses.

## What it does

- **Functional review:** main flows (navigation, forms, checkout, sign-up), broken links, errors in the browser console and on mobile.
- **Browser automation with agent-browser:** walks the site like a user, takes screenshots and records evidence. Project: https://github.com/vercel-labs/agent-browser
- **Security basics (OWASP):** checks against the OWASP Top 10 at a basic level, and reviews security headers.
- **UX/UI checklist:** clarity, hierarchy, calls to action, mobile view, forms, feedback and consistency.
- **SEO + GEO:** classic search engine optimization and GEO (generative engine optimization: how well AI assistants and answer engines can read, understand and cite your pages).
- **Accessibility basics:** alt text, contrast, labels and keyboard access (for a full audit, see `presets/web-accessibility-wcag/`).
- **Report:** findings by severity, with steps to reproduce, evidence and a suggested fix.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Plans the review, splits it and brings you the report | Creates bots or connects apps |
| Functional and UX/UI | Walks the flows with agent-browser and applies the UX/UI checklist | Changes the site |
| Security basics | OWASP Top 10 basic checks and security headers, read-only | Runs intrusive scans |
| SEO, GEO and accessibility | SEO, GEO and accessibility basics | Changes the site or publishes content |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Browsing, screenshots and evidence | agent-browser (https://github.com/vercel-labs/agent-browser) | Playwright | Firefox developer tools (manual) | On Linux run `playwright install-deps` to install browser libraries |
| Automated end-to-end checks | Playwright Test | Selenium | — | Same on the three systems |
| Accessibility basics | axe-core (with Playwright) | Lighthouse | Manual keyboard check | Same on the three systems |
| Security headers | `curl -I` and reading the response headers | Mozilla Observatory (online, free, public sites only) | OWASP ZAP in passive mode | `curl` is included on macOS, Windows 10+ and Linux |
| SEO and GEO | Lighthouse (SEO) | Browser developer tools (manual review of the page source) | Manual review of titles, headings, structured data and `robots.txt` | Lighthouse runs on the three systems |
| Reports | Markdown | LibreOffice Writer (PDF) | — | Same on the three systems |

Only test sites you own or are authorized to test. Passive and read-only checks only.


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Checklists included

### OWASP Top 10 (basic, read-only)

- [ ] Pages served over HTTPS, with HTTP redirected to HTTPS (verify redirects from outside your own network if your network rewrites HTTP).
- [ ] No secrets, keys or private data in the page source, JavaScript files or public repositories.
- [ ] Login and forms do not expose errors with internal details.
- [ ] Admin pages are not public or linked openly.
- [ ] Dependencies and plugins are up to date (check the versions you can see).
- [ ] Cookies use `Secure` and `HttpOnly` where they should.

### Security headers

| Header | What to check |
|---|---|
| `Strict-Transport-Security` | Present on HTTPS responses |
| `Content-Security-Policy` | Present and not too permissive |
| `X-Content-Type-Options` | `nosniff` |
| `X-Frame-Options` or `frame-ancestors` | Protects against clickjacking |
| `Referrer-Policy` | Present |
| `Permissions-Policy` | Present, limits camera, microphone and location |

### UX/UI checklist

- [ ] The main message and the call to action are clear in the first screen.
- [ ] Visual hierarchy: one primary action per section.
- [ ] Works on mobile: readable text, buttons easy to tap, no horizontal scroll.
- [ ] Forms have labels, clear errors and helpful messages.
- [ ] The site gives feedback after each action (loading, success, error).
- [ ] Consistent colors, fonts, spacing and buttons.
- [ ] Real images and official logos, not distorted.

### SEO + GEO checklist

- [ ] Unique, descriptive `<title>` and meta description on each page.
- [ ] One `<h1>` per page and headings in order.
- [ ] Descriptive URLs and internal links.
- [ ] Images with alt text and reasonable weight.
- [ ] Structured data (JSON-LD) for the type of page.
- [ ] `sitemap.xml` and `robots.txt` present and correct.
- [ ] **GEO:** clear answers to common questions, facts with dates and sources, author or organization identified, and content readable without scripts.
- [ ] **GEO:** AI crawlers are not blocked by mistake in `robots.txt`, if you want to be cited.

## Sample result

Illustrative lite report for a demo landing page. Findings are examples.

| # | Area | Finding | Severity | Evidence | Suggested fix |
|---|---|---|---|---|---|
| 1 | Security headers | `Content-Security-Policy` missing | Medium | Response headers captured with `curl -I` | Add a restrictive policy and test it |
| 2 | UX/UI | Two primary buttons compete in the first screen | Low | Mobile screenshot | Keep one primary call to action |
| 3 | SEO | Two pages share the same `<title>` | Medium | Page source | Write a unique title per page |
| 4 | GEO | The FAQ answers are loaded only with scripts | Low | Page without JavaScript | Put the answers in the HTML |
| 5 | Functional | The contact form shows no error when the email is invalid | High | Screenshot and steps | Show a clear validation message |

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Tell the bot which site to review and confirm that you own it or are authorized to test it.
