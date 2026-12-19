# Workflows · QA Starter (Lite)

## 1. Start a review

1. I give the URL and confirm that I own the site or am authorized to test it.
2. Main bot proposes the scope: flows, devices and areas (functional, security basics, UX/UI, SEO + GEO, accessibility basics).
3. The review is registered in the CRM as Draft, if a CRM is connected.
4. I approve the scope.

## 2. Functional and UX/UI review

1. Functional and UX/UI opens the site with agent-browser (or Playwright) on desktop and mobile.
2. It walks the main flows, takes screenshots and notes console errors and broken links.
3. It applies the UX/UI checklist.

## 3. Security basics

1. Security basics reads the response headers and checks the security headers table.
2. It runs the basic OWASP Top 10 checklist, read-only.
3. It records evidence without copying secrets.

## 4. SEO, GEO and accessibility basics

1. SEO, GEO and accessibility runs Lighthouse and reviews the page source.
2. It applies the SEO + GEO checklist and the accessibility basics.
3. It notes what AI assistants would find hard to read or cite.

## 5. Report

1. Main bot merges the findings, removes duplicates and orders them by severity.
2. Each finding has: area, steps, evidence, severity and suggested fix.
3. Status in the CRM: In review.
4. I review the report. It is shared only with my approval. Status in the CRM: Approved, then Delivered.

## 6. Re-test after fixes

1. After I fix something, the bot repeats only the checks of the fixed findings.
2. It marks each one as fixed, not fixed or partly fixed, with new evidence.

## Optional routines

- Every week: lite review of the main flows, read-only, with a short summary.

## Example requests

- "Do a lite QA review of [FILL: URL], desktop and mobile, and give me a report with screenshots."
- "Check the security headers of my site."
- "Review my landing page with the UX/UI checklist."
- "Check the SEO and GEO of my home page."
